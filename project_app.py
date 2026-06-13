import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import random

st.set_page_config(page_title="health2cloud.ai", layout="wide")

st.title("🚀 Space Mission Preemptive Healthcare")
st.subheader("health2cloud.ai — Astronaut Candidate Evaluation")

if 'candidates' not in st.session_state:
    st.session_state.candidates = []

# Sample candidates
if len(st.session_state.candidates) == 0:
    st.session_state.candidates = [
        {"Name": "Dr. Elena Vargas", "Age": 34, "VO2_Max": 62.5, "Bone_Density": 1.38, "Overall": 92},
        {"Name": "Capt. Marcus Okoro", "Age": 39, "VO2_Max": 55.2, "Bone_Density": 1.12, "Overall": 78},
    ]

with st.sidebar:
    st.header("Add Candidate")
    name = st.text_input("Full Name")
    if st.button("Add Candidate"):
        if name:
            st.session_state.candidates.append({
                "Name": name,
                "Age": random.randint(28, 45),
                "VO2_Max": round(random.uniform(45, 68), 1),
                "Bone_Density": round(random.uniform(1.0, 1.45), 2),
                "Overall": random.randint(65, 95)
            })
            st.success(f"Added {name}")

if st.session_state.candidates:
    df = pd.DataFrame(st.session_state.candidates)
    st.dataframe(df, use_container_width=True)

    for cand in st.session_state.candidates:
        with st.expander(f"{cand['Name']} - Overall {cand.get('Overall', 80)}%"):
            # Radar Chart
            categories = ['Cardio', 'Bone', 'BP', 'Strength', 'Psych', 'Radiation']
            values = [cand.get('Overall', 80)] * 6
            fig = go.Figure(go.Scatterpolar(r=values + [values[0]], theta=categories + [categories[0]], fill='toself'))
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
            
            st.write("**Personalized Preemptive Action Plan**")
            st.write("• Cardio & strength training")
            st.write("• Bone density protocol")
            st.write("• Radiation protection diet")
            st.write("• Psychological resilience training")
else:
    st.info("Add candidates from the sidebar")

st.caption("health2cloud.ai © 2026")
