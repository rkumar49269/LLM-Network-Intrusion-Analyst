import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Security Analyst", layout="wide")

st.title("🛡️ LLM-Powered Network Intrusion Analyst")
st.markdown("Comparing traditional ML Ground Truth with LLM Reasoning (Llama 3)")

# Load the results from Phase 2
df = pd.read_csv('security_analysis_results.csv')

# --- SECTION 1: Metrics ---
col1, col2, col3 = st.columns(3)
total_rows = len(df)
# Simple 'Agreement' check: Does the LLM label match the Ground Truth?
matches = df.apply(lambda x: x['Label'].upper() in x['LLM_Analysis'].upper(), axis=1).sum()
accuracy = (matches / total_rows) * 100

col1.metric("Total Flows Analyzed", total_rows)
col2.metric("LLM vs Ground Truth Agreement", f"{accuracy:.1f}%")
col3.metric("Dataset", "CIC-IDS 2017")

# --- SECTION 2: Interactive Explorer ---
st.subheader("🔍 Deep Dive: Flow Analysis")
selected_row = st.selectbox("Select a Network Flow ID", df.index)

row = df.iloc[selected_row]
c1, c2 = st.columns(2)

with c1:
    st.info("**Network Telemetry**")
    st.write(row[['Destination Port', 'Flow Duration', 'Flow Packets/s']])
    st.warning(f"**Ground Truth Label:** {row['Label']}")

with c2:
    st.success("**LLM Expert Reasoning**")
    st.write(row['LLM_Analysis'])

# --- SECTION 3: Visual Distribution ---
st.subheader("📊 Traffic Distribution")
fig = px.pie(df, names='Label', title="Original Dataset Labels")
st.plotly_chart(fig)