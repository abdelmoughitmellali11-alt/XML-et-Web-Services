import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).parent / "HR_dataset_cleaned.csv")

df = load_data()

st.title("HR Analytics Dashboard")
st.caption("Dashboard RH : effectif, turnover, départements, genre, localisation, âge et tendance des recrutements/départs.")

with st.sidebar:
    st.header("Filtres")
    dept = st.multiselect("Département", sorted(df["Department"].dropna().unique()))
    gender = st.multiselect("Genre", sorted(df["Gender"].dropna().unique()))
    location = st.multiselect("Localisation", sorted(df["WorkLocation"].dropna().unique()))
    status = st.multiselect("Statut", sorted(df["StatusClean"].dropna().unique()))
    state = st.multiselect("État", sorted(df["State"].dropna().unique()))
    age_group = st.multiselect("Tranche d'âge", ["20-29", "30-39", "40-49", "50+"])

f = df.copy()
if dept: f = f[f["Department"].isin(dept)]
if gender: f = f[f["Gender"].isin(gender)]
if location: f = f[f["WorkLocation"].isin(location)]
if status: f = f[f["StatusClean"].isin(status)]
if state: f = f[f["State"].isin(state)]
if age_group: f = f[f["AgeGroup"].isin(age_group)]

total = len(f)
terminated = int(f["TerminatedFlag"].sum()) if total else 0
active = total - terminated
turnover = (terminated / total * 100) if total else 0
avg_age = f["Age"].mean() if total else 0
remote = (f["WorkLocation"].eq("Remote").mean() * 100) if total else 0

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Total employés", f"{total:,.0f}")
c2.metric("Actifs", f"{active:,.0f}")
c3.metric("Terminés", f"{terminated:,.0f}")
c4.metric("Turnover", f"{turnover:.1f}%")
c5.metric("Âge moyen", f"{avg_age:.1f}")
c6.metric("Remote", f"{remote:.1f}%")

st.info("Le statut utilisé pour les KPI est construit à partir de TerminatedFlag : 0 = Active, 1 = Terminated. Les incohérences avec le statut texte original sont conservées dans DataStatusMismatch.")

col1, col2 = st.columns([1.4, 1])
with col1:
    dept_counts = f.groupby("Department", as_index=False).size().sort_values("size", ascending=False)
    fig = px.bar(dept_counts, x="size", y="Department", orientation="h", title="Effectif par département", labels={"size":"Employés"})
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=520)
    st.plotly_chart(fig, use_container_width=True)
with col2:
    gender_counts = f.groupby("Gender", as_index=False).size()
    fig = px.pie(gender_counts, values="size", names="Gender", hole=.45, title="Répartition par genre")
    st.plotly_chart(fig, use_container_width=True)
    loc_counts = f.groupby("WorkLocation", as_index=False).size()
    fig = px.pie(loc_counts, values="size", names="WorkLocation", hole=.45, title="HQ vs Remote")
    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    hires = f.dropna(subset=["HireYear"]).groupby("HireYear", as_index=False).size().rename(columns={"size":"Recrutements"})
    terms = f[(f["TerminatedFlag"]==1) & (f["TermYear"].notna())].groupby("TermYear", as_index=False).size().rename(columns={"TermYear":"HireYear","size":"Départs"})
    trend = hires.merge(terms, on="HireYear", how="outer").fillna(0).sort_values("HireYear")
    trend = trend.rename(columns={"HireYear":"Année"})
    fig = px.line(trend, x="Année", y=["Recrutements","Départs"], markers=True, title="Recrutements et départs par année")
    st.plotly_chart(fig, use_container_width=True)
with col4:
    age_counts = f.groupby("AgeGroup", as_index=False).size()
    fig = px.bar(age_counts, x="AgeGroup", y="size", title="Répartition par tranche d'âge", labels={"size":"Employés", "AgeGroup":"Tranche d'âge"})
    st.plotly_chart(fig, use_container_width=True)

col5, col6 = st.columns(2)
with col5:
    city_counts = f.groupby("City", as_index=False).size().sort_values("size", ascending=False).head(15)
    fig = px.bar(city_counts, x="size", y="City", orientation="h", title="Top villes", labels={"size":"Employés"})
    fig.update_layout(yaxis={'categoryorder':'total ascending'}, height=500)
    st.plotly_chart(fig, use_container_width=True)
with col6:
    dept_summary = f.groupby("Department").agg(
        Employees=("EmployeeID", "count"),
        Terminated=("TerminatedFlag", "sum"),
        Avg_Age=("Age", "mean"),
        Remote_Rate=("WorkLocation", lambda x: (x.eq("Remote").mean()*100))
    ).reset_index()
    dept_summary["Turnover_Rate"] = dept_summary["Terminated"] / dept_summary["Employees"] * 100
    st.subheader("Résumé par département")
    st.dataframe(dept_summary.sort_values("Employees", ascending=False), use_container_width=True, hide_index=True)

st.subheader("Qualité des données")
st.write(f"Lignes avec incohérence entre OriginalEmploymentStatus et TerminatedFlag : {df['DataStatusMismatch'].eq('Yes').sum():,}")
st.dataframe(f.head(100), use_container_width=True, hide_index=True)
