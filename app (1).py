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
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

html, body, [class*="css"] { font-family:'DM Sans',sans-serif; font-size:16px; }
.stApp { background:#f4f7fb; color:#172b45; }
.block-container { max-width:1360px; padding-top:2rem; padding-bottom:3rem; }
[data-testid="stSidebar"] { background:#ffffff; border-right:1px solid #dce5ef; }
[data-testid="stSidebar"] * { color:#20334b; }
[data-testid="stSidebar"] .block-container { padding-top:1.6rem; }
.hero {
  padding:32px 36px; border:1px solid #d8e6f2; border-radius:22px;
  background:linear-gradient(115deg,#123b61,#155b70);
  box-shadow:0 10px 30px rgba(27,57,88,.10); margin-bottom:24px;
}
.eyebrow { color:#baf4e8; font-size:14px; font-weight:800; letter-spacing:1px; }
.hero h1 { font-family:'Manrope',sans-serif; font-size:clamp(32px,4vw,48px); line-height:1.16; margin:12px 0; color:#ffffff; }
.hero p { color:#e4edf6; font-size:18px; max-width:760px; margin:0; line-height:1.65; }
.pill { display:inline-block; margin:18px 8px 0 0; padding:8px 13px; border-radius:24px; background:#e2f6f1; border:1px solid #a9e4d8; color:#14594f; font-size:13px; font-weight:700; }
.section-head { font-family:'Manrope',sans-serif; color:#18324e; font-size:25px; font-weight:800; margin:8px 0 6px; }
.section-sub { color:#52677f; font-size:16px; line-height:1.55; margin-bottom:18px; }
.panel { background:#ffffff; border:1px solid #dce5ef; border-radius:18px; padding:22px 24px; margin-bottom:18px; box-shadow:0 4px 14px rgba(30,55,80,.04); }
.metric-card { background:#ffffff; border:1px solid #dce5ef; border-radius:16px; padding:20px; min-height:112px; box-shadow:0 4px 14px rgba(30,55,80,.04); }
.metric-label { color:#536a83; font-size:14px; font-weight:700; letter-spacing:.2px; }
.metric-value { color:#153b5b; font-family:'Manrope',sans-serif; font-size:26px; font-weight:800; margin-top:8px; }
.result-card { border-radius:18px; padding:24px; border:1px solid #c9d9e7; background:#ffffff; }
.result-risk { border-color:#e9b6b6; background:#fff4f3; }
.result-safe { border-color:#a9ddc9; background:#effaf5; }
.result-title { font-family:'Manrope',sans-serif; font-size:25px; font-weight:800; margin:0 0 8px; color:#18324e; }
.result-copy { color:#344b63; font-size:16px; line-height:1.7; }
div.stButton > button, div[data-testid="stFormSubmitButton"] button {
 width:100%; border:0; border-radius:12px; min-height:52px;
 background:#087f78; color:#ffffff; font-size:16px; font-weight:800;
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] button:hover { background:#066b65; color:#ffffff; border:0; }
.stTextInput label, .stNumberInput label, .stSelectbox label, [data-testid="stWidgetLabel"] p {
 color:#203b56!important; font-size:15px!important; font-weight:700!important;
}
div[data-baseweb="select"] > div, div[data-testid="stNumberInput"] input {
 background:#ffffff!important; border:1px solid #b9c9d9!important; color:#172b45!important;
 border-radius:10px!important; min-height:44px;
}
div[data-baseweb="select"] *, div[data-testid="stNumberInput"] input { color:#172b45!important; }
.stMarkdown, .stMarkdown p, .stCaption, [data-testid="stCaptionContainer"] {
 color:#40566f;
}
.stProgress > div > div > div > div { background:#07877d; }
hr { border-color:#dce5ef; }
small, .muted { color:#52677f; }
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
