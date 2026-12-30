import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="UPI Shield | Fraud Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

@st.cache_resource
def load_bundle():
    return joblib.load("model (1).pkl")

bundle = load_bundle()
model = bundle["model"]
threshold_table = bundle["threshold_table"]
features = bundle["features"]

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root { --ink:#eaf2ff; --muted:#91a4bf; --line:rgba(148,174,211,.16); }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 12% 0%, rgba(25,112,190,.20), transparent 34%),
    radial-gradient(ellipse at 92% 12%, rgba(0,210,190,.10), transparent 28%),
    #07111f;
  color:var(--ink);
}
.block-container { max-width:1440px; padding-top:2.2rem; padding-bottom:3rem; }
[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#0d1b2d 0%,#091523 100%);
  border-right:1px solid var(--line);
}
[data-testid="stSidebar"] .block-container { padding-top:2rem; }
.hero {
  padding:30px 34px; border:1px solid rgba(91,160,220,.24); border-radius:24px;
  background:linear-gradient(115deg,rgba(19,48,78,.96),rgba(12,31,50,.92) 58%,rgba(8,47,55,.88));
  box-shadow:0 18px 60px rgba(0,0,0,.22); margin-bottom:24px;
}
.eyebrow { color:#63e5d2; font-size:12px; font-weight:800; letter-spacing:2.4px; text-transform:uppercase; }
.hero h1 { font-family:'Space Grotesk',sans-serif; font-size:clamp(30px,4vw,48px); line-height:1.08; margin:12px 0 10px; color:#f4f8ff; }
.hero p { color:#a9bad0; font-size:15px; max-width:700px; margin:0; line-height:1.65; }
.pill {
 display:inline-block; margin:18px 8px 0 0; padding:7px 12px; border-radius:30px;
 background:rgba(77,216,201,.09); border:1px solid rgba(77,216,201,.22);
 color:#a7f5e9; font-size:11px; font-weight:700; letter-spacing:.5px;
}
.section-head { font-family:'Space Grotesk',sans-serif; color:#eff6ff; font-size:22px; font-weight:700; margin:6px 0 4px; }
.section-sub { color:#8fa4bd; font-size:13px; margin-bottom:18px; }
.panel {
 background:linear-gradient(145deg,rgba(17,35,56,.94),rgba(12,27,44,.94));
 border:1px solid var(--line); border-radius:20px; padding:22px 24px; margin-bottom:18px;
}
.metric-card {
 background:linear-gradient(145deg,rgba(18,43,66,.96),rgba(11,27,44,.96));
 border:1px solid rgba(121,164,205,.18); border-radius:17px; padding:18px 20px;
 min-height:108px;
}
.metric-label { color:#91a8c2; font-size:11px; text-transform:uppercase; letter-spacing:1.4px; font-weight:700; }
.metric-value { color:#f1f7ff; font-family:'Space Grotesk',sans-serif; font-size:27px; font-weight:700; margin-top:7px; }
.result-card {
 border-radius:20px; padding:24px; border:1px solid rgba(255,255,255,.12);
 background:linear-gradient(135deg,rgba(20,53,73,.96),rgba(12,31,49,.96));
}
.result-risk { border-color:rgba(255,105,105,.42); background:linear-gradient(135deg,rgba(82,31,43,.55),rgba(25,29,46,.98)); }
.result-safe { border-color:rgba(62,220,174,.36); background:linear-gradient(135deg,rgba(16,68,62,.50),rgba(15,35,49,.98)); }
.result-title { font-family:'Space Grotesk',sans-serif; font-size:25px; font-weight:700; margin:0 0 8px; color:#f4f8ff; }
.result-copy { color:#b2c2d5; font-size:14px; line-height:1.6; }
div.stButton > button, div[data-testid="stFormSubmitButton"] button {
  width:100%; border:0; border-radius:12px; min-height:48px;
  background:linear-gradient(100deg,#14b8a6,#2685d8); color:white; font-weight:800;
  letter-spacing:.3px; box-shadow:0 8px 22px rgba(20,184,166,.18);
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] button:hover {
  border:0; color:white; filter:brightness(1.1); transform:translateY(-1px);
}
.stTextInput label, .stNumberInput label, .stSelectbox label { color:#c3d1e2!important; font-weight:600!important; }
div[data-baseweb="select"] > div, div[data-testid="stNumberInput"] input {
  background:#0b1b2c!important; border-color:#29415c!important; color:#eff6ff!important; border-radius:10px!important;
}
.stProgress > div > div > div > div { background:linear-gradient(90deg,#16c6ae,#48a5f5); }
hr { border-color:var(--line); }
small, .muted { color:#91a4bf; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ---------- Business-cost threshold ----------
with st.sidebar:
    st.markdown('<div class="eyebrow">UPI SHIELD / CONTROL PANEL</div>', unsafe_allow_html=True)
    st.markdown("### Decision settings")
    st.caption("Tune the relative business impact of missed fraud and unnecessary alerts.")
    fn_cost = st.number_input(
        "False-negative cost",
        min_value=1.0, value=10.0, step=1.0,
        help="Cost assigned to a fraudulent transaction that is missed.",
    )
    fp_cost = st.number_input(
        "False-positive cost",
        min_value=0.1, value=1.0, step=0.5,
        help="Cost assigned to a legitimate transaction that is incorrectly flagged.",
    )
    cost = threshold_table[:, 3] * fn_cost + threshold_table[:, 2] * fp_cost
    best_idx = int(np.argmin(cost))
    threshold = float(threshold_table[best_idx, 0])
    st.divider()
    st.metric("Active decision threshold", f"{threshold:.2%}")
    st.caption("Selected by minimizing the weighted validation cost.")
    st.markdown("---")
    st.caption("This is a demonstration interface. It does not connect to a bank or payment network.")

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">INTELLIGENT TRANSACTION MONITORING</div>
  <h1>UPI Fraud Detection</h1>
  <p>Evaluate transaction signals, estimate fraud probability, and apply a configurable decision threshold through a clean, explainable risk-scoring workflow.</p>
  <span class="pill">MACHINE LEARNING</span>
  <span class="pill">RISK SCORING</span>
  <span class="pill">COST-AWARE DECISIONS</span>
</div>
""", unsafe_allow_html=True)

top1, top2, top3 = st.columns(3)
with top1:
    st.markdown('<div class="metric-card"><div class="metric-label">Analysis mode</div><div class="metric-value">Real-time UI</div></div>', unsafe_allow_html=True)
with top2:
    st.markdown('<div class="metric-card"><div class="metric-label">Model type</div><div class="metric-value">Random Forest</div></div>', unsafe_allow_html=True)
with top3:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Decision threshold</div><div class="metric-value">{threshold:.1%}</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
left, right = st.columns([1.35, 0.75], gap="large")

with left:
    st.markdown('<div class="section-head">Transaction assessment</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Enter the transaction attributes below to generate a risk assessment.</div>', unsafe_allow_html=True)
    with st.form("transaction_form", border=True):
        st.markdown("**01 / Transaction details**")
        c1, c2 = st.columns(2)
        with c1:
            amount = st.number_input("Transaction amount", min_value=0.0, value=1500.0, step=100.0, help="Amount associated with the transaction.")
            tx_type = st.selectbox("Transaction type", ["ATM Withdrawal", "Bill Payment", "POS Payment", "Bank Transfer", "Online Purchase"])
            time = st.number_input("Transaction hour (0–23)", min_value=0.0, max_value=23.0, value=14.0, step=1.0)
        with c2:
            payment = st.selectbox("Payment method", ["UPI", "Credit Card", "Net Banking", "Debit Card", "Invalid Method"])
            device = st.selectbox("Device used", ["Mobile", "Desktop", "Tablet", "Unknown Device"])
            location = st.selectbox("Location", ["San Francisco", "New York", "Chicago", "Los Angeles", "Miami", "Boston", "Houston", "Seattle"])
        st.markdown("---")
        st.markdown("**02 / Account activity**")
        a1, a2, a3 = st.columns(3)
        with a1:
            previous_fraud = st.number_input("Previous fraud count", min_value=0, value=0, step=1)
        with a2:
            account_age = st.number_input("Account age (days)", min_value=0, value=60, step=1)
        with a3:
            tx_24h = st.number_input("Transactions in 24h", min_value=0, value=5, step=1)
        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button(" ANALYZE TRANSACTION  → ", use_container_width=True)

with right:
    st.markdown('<div class="section-head">How it works</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="panel">
      <div class="eyebrow">RISK ENGINE</div>
      <h3 style="color:#f1f7ff;margin:12px 0 8px;">From input to insight</h3>
      <p class="result-copy">The saved preprocessing and classification pipeline evaluates the supplied transaction attributes.</p>
      <p class="result-copy"><b style="color:#66e4d3;">01</b> &nbsp; Capture transaction signals</p>
      <p class="result-copy"><b style="color:#66e4d3;">02</b> &nbsp; Generate fraud probability</p>
      <p class="result-copy"><b style="color:#66e4d3;">03</b> &nbsp; Apply the active threshold</p>
      <p class="result-copy"><b style="color:#66e4d3;">04</b> &nbsp; Display the risk decision</p>
    </div>
    <div class="panel">
      <div class="eyebrow">DECISION LOGIC</div>
      <p class="result-copy">The threshold balances the configured cost of missed fraud against the cost of incorrectly flagging a genuine transaction.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- Prediction ----------
if submitted:
    row = pd.DataFrame([{
        "Transaction_Amount": amount,
        "Transaction_Type": tx_type,
        "Time_of_Transaction": time,
        "Device_Used": device,
        "Location": location,
        "Previous_Fraudulent_Transactions": previous_fraud,
        "Account_Age": account_age,
        "Number_of_Transactions_Last_24H": tx_24h,
        "Payment_Method": payment,
    }], columns=features)

    probability = float(model.predict_proba(row)[0, 1])
    is_fraud = probability >= threshold
    status_class = "result-risk" if is_fraud else "result-safe"
    status_title = "Potential fraud detected" if is_fraud else "Transaction appears legitimate"
    status_icon = "⚠️" if is_fraud else "✓"
    explanation = (
        f"The estimated score is above the active decision threshold of {threshold:.2%}."
        if is_fraud else
        f"The estimated score is below the active decision threshold of {threshold:.2%}."
    )

    st.markdown("---")
    st.markdown('<div class="eyebrow">ASSESSMENT COMPLETE</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-head">Transaction risk result</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="result-card {status_class}"><div class="result-title">{status_icon} &nbsp; {status_title}</div><div class="result-copy">{explanation}</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    r1, r2, r3 = st.columns(3)
    with r1:
        st.metric("Fraud probability", f"{probability:.2%}")
    with r2:
        st.metric("Decision threshold", f"{threshold:.2%}")
    with r3:
        st.metric("Model output", "Potential fraud" if is_fraud else "Appears legitimate")
    st.progress(float(np.clip(probability, 0.0, 1.0)), text="Estimated fraud probability")
    st.caption("This is a model-generated risk estimate, not confirmation of fraud. Review important decisions independently.")

# ---------- Model details ----------
with st.expander("Model information & responsible use"):
    m1, m2 = st.columns(2)
    with m1:
        st.metric("Validation ROC-AUC", f"{float(bundle['auc']):.3f}")
    with m2:
        st.metric("Decision threshold", f"{threshold:.2%}")
    st.write(
        "The application uses a saved Random Forest pipeline and a validation-derived threshold table. "
        "Changing the business-cost inputs changes the decision threshold, not the model's underlying predictive ability."
    )
    st.caption(
        "Educational demonstration only. It is not connected to a bank, UPI provider, or live payment stream, "
        "and must not be used as the sole basis for real financial decisions."
    )

st.markdown("---")
st.markdown(
    '<div style="text-align:center;color:#7187a1;font-size:12px;padding:8px 0;">UPI SHIELD · MACHINE LEARNING FRAUD-RISK DEMONSTRATION</div>',
    unsafe_allow_html=True,
)
