import streamlit as st
import plotly.graph_objects as go

# Page configuration
st.set_page_config(page_title="IIPS Explorer", layout="centered", initial_sidebar_state="expanded")

# Title and Disclaimer
st.title("🧬 Interactive IIPS (Integrated Inflammatory Profile Score) Explorer")
st.markdown("""
**📝 Disclaimer:**
This is a **conceptual demonstrator** designed to visually illustrate the relative biological contributions of IFN-γ, IL-2, and IL-10 to the systemic inflammatory burden in COPD. 

It is built upon the **Predictor Importance** weights derived from the Automated Linear Modeling (ALM) framework in SPSS. Please note that this simplified visualization tool does not replicate the proprietary Auto Data Preparation (ADP) algorithms (e.g., outlier handling, algorithmic rescaling) utilized internally by SPSS during actual model training. Therefore, it is intended strictly for **educational exploration, peer review, and mechanistic demonstration**, rather than exact clinical diagnosis.
""")

st.divider()

# Section 1: User Inputs
st.header("1. Input Patient Cytokine Levels (Z-scores)")
st.caption("Adjust the sliders to set the standardized cytokine concentrations (range: -3.0 to +3.0). A Z-score of 0 represents the cohort mean.")

# Sliders
ifn_gamma = st.slider("🔴 IFN-γ (Primary Pro-inflammatory Driver)", min_value=-3.0, max_value=3.0, value=1.5, step=0.1)
il_2 = st.slider("🟠 IL-2 (Secondary Pro-inflammatory Driver)", min_value=-3.0, max_value=3.0, value=0.8, step=0.1)
il_10 = st.slider("🟢 IL-10 (Immunomodulatory / Anti-inflammatory)", min_value=-3.0, max_value=3.0, value=-0.5, step=0.1)

# Predictor Importance Weights extracted from SPSS ALM
w_ifn = 0.579
w_il2 = 0.271
w_il10 = 0.151

# Calculate simplified IIPS score (Weighted linear combination for demonstration)
score = (ifn_gamma * w_ifn) + (il_2 * w_il2) + (il_10 * w_il10)

st.divider()

# Section 2: Results Display
st.header("2. Real-Time Assessment Results")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Score & Predicted Severity")
    st.metric(label="Composite IIPS Score", value=f"{score:.2f}")
    
    # Simulated GOLD Stage Prediction (Demonstrational thresholds)
    gold_stage = 1
    if score > 1.2:
        gold_stage = 4
        severity_color = "🔴 Very Severe"
    elif score > 0.3:
        gold_stage = 3
        severity_color = "🟠 Severe"
    elif score > -0.8:
        gold_stage = 2
        severity_color = "🟡 Moderate"
    else:
        gold_stage = 1
        severity_color = "🟢 Mild"
        
    st.metric(label=f"Predicted GOLD Stage", value=f"Grade {gold_stage}")
    st.caption(f"Current Status: {severity_color}")

with col2:
    st.subheader("Relative Cytokine Contribution")
    # Calculate absolute contributions for the pie chart
    abs_ifn = abs(ifn_gamma * w_ifn)
    abs_il2 = abs(il_2 * w_il2)
    abs_il10 = abs(il_10 * w_il10)
    
    # Prevent chart error if all values are zero
    if abs_ifn + abs_il2 + abs_il10 == 0:
        abs_ifn = 0.001
        
    labels = ['IFN-γ (Weight: 57.9%)', 'IL-2 (Weight: 27.1%)', 'IL-10 (Weight: 15.1%)']
    values = [abs_ifn, abs_il2, abs_il10]
    colors = ['#ef553b', '#fdca26', '#00cc96']

    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.4, marker=dict(colors=colors))])
    fig.update_layout(
        margin=dict(t=10, b=10, l=10, r=10),
        showlegend=False,
        annotations=[dict(text='Drivers', x=0.5, y=0.5, font_size=16, showarrow=False)]
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption("Developed using Streamlit & Plotly. Interactive tool prepared for manuscript peer-review.")
