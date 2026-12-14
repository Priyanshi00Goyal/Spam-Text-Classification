
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="REDLINE | SMS Threat Detector",
    page_icon="🔴",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# PROJECT PATHS
# =========================================================
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "spam_classifier.pkl"
VECTORIZER_PATH = BASE_DIR / "models" / "tfidf_vectorizer.pkl"
RESULTS_PATH = BASE_DIR / "outputs" / "evaluation_results.csv"


# =========================================================
# LOAD MODEL
# =========================================================
@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    return model, vectorizer


# =========================================================
# REDLINE DARK CYBERSECURITY THEME
# =========================================================
st.markdown(
    """
    <style>
    /* ---------- GLOBAL ---------- */
    :root {
        --bg: #080808;
        --panel: #111111;
        --panel2: #171717;
        --border: #303030;
        --red: #ff3030;
        --red-dark: #a80000;
        --text: #f5f5f5;
        --muted: #a1a1aa;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 50% -15%,
                rgba(180, 0, 0, 0.16), transparent 48%),
            #080808;
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: rgba(8, 8, 8, 0.92);
    }

    [data-testid="stAppViewContainer"] {
        background-color: transparent;
    }

    .block-container {
        max-width: 1350px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4, p, label, li {
        color: var(--text);
    }

    [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    /* ---------- SIDEBAR ---------- */
    [data-testid="stSidebar"] {
        background: #0c0c0c;
        border-right: 1px solid #303030;
    }

    [data-testid="stSidebar"] > div:first-child {
        background: transparent;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #ff3939;
    }

    [data-testid="stSidebar"] hr {
        border-color: #303030;
    }

    /* ---------- HERO ---------- */
    .hero {
        position: relative;
        overflow: hidden;
        background: linear-gradient(120deg, #151515, #100909 75%);
        border: 1px solid #4a2020;
        border-left: 4px solid #ff3030;
        border-radius: 18px;
        padding: 32px;
        margin-bottom: 25px;
        box-shadow: 0 0 32px rgba(255, 0, 0, 0.06);
    }

    .hero::after {
        content: "";
        position: absolute;
        width: 180px;
        height: 180px;
        right: -60px;
        top: -60px;
        border-radius: 50%;
        border: 1px solid rgba(255, 48, 48, 0.18);
        box-shadow:
            0 0 0 22px rgba(255, 48, 48, 0.025),
            0 0 0 44px rgba(255, 48, 48, 0.02);
        pointer-events: none;
    }

    .eyebrow {
        color: #ff4747;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .hero h1 {
        color: #ffffff;
        font-size: clamp(32px, 4vw, 48px);
        line-height: 1.12;
        font-weight: 850;
        margin: 0 0 14px 0;
    }

    .hero h1 span {
        color: #ff3030;
        text-shadow: 0 0 22px rgba(255, 48, 48, 0.22);
    }

    .hero p {
        color: #b5b5bd;
        font-size: 15px;
        line-height: 1.8;
        max-width: 760px;
        margin: 0;
    }

    /* ---------- STATUS BAR ---------- */
    .status-bar {
        display: flex;
        align-items: center;
        flex-wrap: wrap;
        gap: 10px;
        background: #111111;
        border: 1px solid #292929;
        border-radius: 10px;
        padding: 12px 16px;
        margin: 16px 0 25px 0;
        color: #c4c4c4;
        font-size: 12px;
        letter-spacing: 0.5px;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        display: inline-block;
        background: #ff3030;
        box-shadow: 0 0 10px #ff3030;
        margin-right: 5px;
    }

    .status-divider {
        color: #414141;
    }

    /* ---------- SECTION HEADINGS ---------- */
    .section-heading {
        font-size: 21px;
        font-weight: 800;
        color: #ffffff;
        margin: 24px 0 8px 0;
    }

    .section-subtitle {
        color: #9999a3;
        font-size: 13px;
        line-height: 1.7;
        margin-bottom: 18px;
    }

    /* ---------- CARDS ---------- */
    .metric-card {
        background: linear-gradient(145deg, #171717, #101010);
        border: 1px solid #303030;
        border-radius: 14px;
        padding: 20px;
        min-height: 125px;
        margin-bottom: 12px;
    }

    .metric-card.red {
        border-color: #672020;
        box-shadow: inset 0 1px 0 rgba(255, 48, 48, 0.09);
    }

    .metric-label {
        color: #a1a1aa;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.4px;
        text-transform: uppercase;
    }

    .metric-value {
        color: #ffffff;
        font-size: 27px;
        font-weight: 850;
        margin-top: 12px;
    }

    .metric-value.red-text {
        color: #ff4040;
        text-shadow: 0 0 16px rgba(255, 48, 48, 0.18);
    }

    .metric-note {
        color: #85858f;
        font-size: 12px;
        margin-top: 5px;
    }

    .feature-card {
        background: #121212;
        border: 1px solid #2d2d2d;
        border-radius: 13px;
        padding: 19px;
        min-height: 145px;
    }

    .feature-number {
        color: #ff3939;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .feature-title {
        color: #ffffff;
        font-size: 17px;
        font-weight: 750;
        margin: 11px 0 7px 0;
    }

    .feature-description {
        color: #a1a1aa;
        font-size: 13px;
        line-height: 1.65;
    }

    /* ---------- DETECTION RESULTS ---------- */
    .result-card {
        background: #121212;
        border-radius: 14px;
        padding: 24px;
        margin: 18px 0;
        border: 1px solid #383838;
    }

    .result-card.spam {
        background: linear-gradient(110deg, #210b0b, #121212 85%);
        border: 1px solid #9c2525;
        border-left: 5px solid #ff3030;
        box-shadow: 0 0 25px rgba(255, 0, 0, 0.07);
    }

    .result-card.ham {
        background: linear-gradient(110deg, #102018, #121212 85%);
        border: 1px solid #285b3d;
        border-left: 5px solid #35c77a;
    }

    .result-kicker {
        color: #b3b3bd;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 10px;
    }

    .result-title {
        font-size: 29px;
        font-weight: 900;
        margin-bottom: 9px;
    }

    .result-title.spam-text {
        color: #ff4141;
        text-shadow: 0 0 18px rgba(255, 48, 48, 0.16);
    }

    .result-title.ham-text {
        color: #49d58a;
    }

    .result-description {
        color: #c1c1c8;
        font-size: 14px;
        line-height: 1.8;
    }

    /* ---------- INPUTS ---------- */
    .stTextArea textarea {
        background-color: #101010 !important;
        color: #f5f5f5 !important;
        border: 1px solid #3a3a3a !important;
        border-radius: 12px !important;
        caret-color: #ff3030;
    }

    .stTextArea textarea:focus {
        border-color: #ff3030 !important;
        box-shadow: 0 0 0 1px #ff3030 !important;
    }

    [data-baseweb="select"] > div {
        background-color: #141414 !important;
        border-color: #3a3a3a !important;
        color: #ffffff !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"] {
        background-color: #171717 !important;
    }

    .stRadio label,
    .stCheckbox label {
        color: #e5e5e5 !important;
    }

    /* ---------- BUTTONS ---------- */
    div.stButton > button {
        background: linear-gradient(100deg, #c90000, #ff3030);
        color: #ffffff !important;
        border: 1px solid #ff4545;
        border-radius: 9px;
        font-weight: 800;
        min-height: 45px;
        transition: all 0.2s ease;
        box-shadow: 0 0 14px rgba(255, 0, 0, 0.07);
    }

    div.stButton > button:hover {
        background: linear-gradient(100deg, #e00000, #ff4545);
        border-color: #ff6565;
        box-shadow: 0 0 22px rgba(255, 0, 0, 0.2);
        transform: translateY(-1px);
    }

    div.stButton > button:focus {
        border-color: #ff7777;
        color: #ffffff !important;
    }

    /* ---------- METRICS ---------- */
    [data-testid="stMetric"] {
        background: #121212;
        border: 1px solid #303030;
        padding: 16px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #a6a6b0 !important;
    }

    [data-testid="stMetricValue"] {
        color: #ff4141 !important;
    }

    [data-testid="stMetricDelta"] {
        color: #d0d0d0 !important;
    }

    /* ---------- PROGRESS ---------- */
    [data-testid="stProgressBar"] > div {
        background: #333333;
    }

    [data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #a80000, #ff3030);
    }

    /* ---------- TABLES / DATAFRAMES ---------- */
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid #303030;
        border-radius: 10px;
        overflow: hidden;
    }

    /* ---------- ALERTS ---------- */
    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* ---------- EXPANDERS ---------- */
    [data-testid="stExpander"] {
        background: #111111;
        border: 1px solid #303030;
        border-radius: 10px;
    }

    /* ---------- LINKS ---------- */
    a {
        color: #ff5252 !important;
    }

    /* ---------- FOOTER ---------- */
    .footer {
        border-top: 1px solid #2c2c2c;
        margin-top: 42px;
        padding-top: 22px;
        text-align: center;
        color: #777780;
        font-size: 12px;
        line-height: 1.9;
    }

    .footer span {
        color: #ff3939;
        font-weight: 700;
    }

    /* ---------- MOBILE ---------- */
    @media (max-width: 700px) {
        .hero {
            padding: 23px;
        }

        .hero h1 {
            font-size: 31px;
        }

        .block-container {
            padding-top: 1rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# LOAD MODEL ARTIFACTS
# =========================================================
try:
    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        st.error(
            "Model files are missing. Run the notebook's model-saving "
            "cell before starting the application."
        )
        st.stop()

    model, vectorizer = load_artifacts()

except Exception as exc:
    st.error(f"Unable to load model artifacts: {exc}")
    st.stop()


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:
    st.markdown(
        """
        <div style="padding: 10px 0 5px 0;">
            <div style="font-size: 12px; letter-spacing: 3px;
                        color: #ff4040; font-weight: 900;">
                ◉ REDLINE
            </div>
            <div style="font-size: 22px; font-weight: 850;
                        color: #ffffff; margin-top: 5px;">
                THREAT CENTER
            </div>
            <div style="font-size: 12px; color: #92929c;
                        margin-top: 4px;">
                SMS Intelligence System
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "SYSTEM NAVIGATION",
        [
            "Threat Scanner",
            "Model Analytics",
            "System Information"
        ],
        index=0
    )

    st.divider()

    st.markdown("### ◈ MODEL STATUS")

    st.markdown(
        """
        <div style="background:#151515; border:1px solid #303030;
                    border-radius:10px; padding:13px;">
            <div style="color:#48d68a; font-size:12px;
                        font-weight:800;">
                ● MODEL LOADED
            </div>
            <div style="color:#aaaaB3; font-size:12px;
                        margin-top:8px; line-height:1.8;">
                Algorithm: Naive Bayes<br>
                Features: TF-IDF<br>
                Task: Binary Classification
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("REDLINE v1.0")
    st.caption("Machine Learning · NLP · Python")


# =========================================================
# MAIN HERO
# =========================================================
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">◉ SECURITY INTELLIGENCE / NLP</div>
        <h1>RED<span>LINE</span></h1>
        <p>
            SMS THREAT DETECTION SYSTEM<br>
            Analyze suspicious messages. Detect spam patterns.
            Get an instant machine learning prediction through a
            dark, security-focused control center.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="status-bar">
        <span><span class="status-dot"></span> CLASSIFIER READY</span>
        <span class="status-divider">|</span>
        <span>TEXT ANALYSIS ACTIVE</span>
        <span class="status-divider">|</span>
        <span>TF-IDF + NAIVE BAYES</span>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# PAGE 1 — THREAT SCANNER
# =========================================================
if page == "Threat Scanner":

    st.markdown(
        '<div class="section-heading">◈ Message Threat Scanner</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Submit an SMS message to classify it as likely spam or legitimate.
            No message history is stored by this application.
        </div>
        """,
        unsafe_allow_html=True
    )

    examples = {
        "Choose a test message": "",
        "01 / Suspicious prize notification": (
            "Congratulations! You have won a free prize. "
            "Call now to claim your reward!"
        ),
        "02 / Everyday conversation": (
            "Hey, are we meeting for lunch today? "
            "Let me know when you are free."
        ),
        "03 / Urgent promotional offer": (
            "URGENT! Claim your exclusive reward now. "
            "Reply immediately to receive your offer."
        ),
        "04 / College-related message": (
            "Please send me the class notes when you are free."
        )
    }

    selected_example = st.selectbox(
        "LOAD SAMPLE MESSAGE",
        list(examples.keys()),
        key="sample_selector"
    )

    # Use session state so the selected sample populates the text box.
    if (
        "last_sample" not in st.session_state
        or st.session_state.last_sample != selected_example
    ):
        st.session_state.last_sample = selected_example
        st.session_state.sms_input = examples[selected_example]

    message = st.text_area(
        "MESSAGE INPUT",
        key="sms_input",
        height=155,
        max_chars=10000,
        placeholder="Paste the SMS message you want to inspect...",
        help="Avoid entering passwords, OTPs, or other private information."
    )

    left_button, right_button = st.columns([3, 1])

    with left_button:
        analyze = st.button(
            "◉  SCAN MESSAGE",
            use_container_width=True
        )

    with right_button:
        clear = st.button(
            "CLEAR INPUT",
            use_container_width=True
        )

    if clear:
        st.session_state.sms_input = ""
        st.session_state.last_sample = "Choose a test message"
        st.session_state.sample_selector = "Choose a test message"
        st.rerun()

    if analyze:
        cleaned_message = message.strip()

        if not cleaned_message:
            st.warning("Enter a message before starting the scan.")

        else:
            message_features = vectorizer.transform([cleaned_message])
            prediction = int(model.predict(message_features)[0])
            probabilities = model.predict_proba(message_features)[0]

            classes = list(model.classes_)
            spam_index = classes.index(1)
            ham_index = classes.index(0)
            predicted_index = classes.index(prediction)

            confidence = float(probabilities[predicted_index]) * 100
            spam_probability = float(probabilities[spam_index]) * 100
            ham_probability = float(probabilities[ham_index]) * 100

            st.markdown(
                '<div class="section-heading">◈ Scan Report</div>',
                unsafe_allow_html=True
            )

            if prediction == 1:
                st.markdown(
                    """
                    <div class="result-card spam">
                        <div class="result-kicker">
                            SCAN RESULT / THREAT INDICATOR
                        </div>
                        <div class="result-title spam-text">
                            ⚠ SPAM DETECTED
                        </div>
                        <div class="result-description">
                            This message matches patterns associated with
                            spam in the training data. Treat unexpected
                            offers, suspicious links, and requests for
                            sensitive information with caution.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    """
                    <div class="result-card ham">
                        <div class="result-kicker">
                            SCAN RESULT / MESSAGE CLASSIFICATION
                        </div>
                        <div class="result-title ham-text">
                            ✓ LIKELY LEGITIMATE
                        </div>
                        <div class="result-description">
                            The model classified this message as legitimate
                            (ham). This does not prove that the sender or
                            message is safe. Verify suspicious requests independently.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            metric1, metric2, metric3 = st.columns(3)

            with metric1:
                st.markdown(
                    f"""
                    <div class="metric-card red">
                        <div class="metric-label">CLASSIFICATION</div>
                        <div class="metric-value red-text">
                            {"SPAM" if prediction == 1 else "HAM"}
                        </div>
                        <div class="metric-note">Predicted category</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with metric2:
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="metric-label">PREDICTION SCORE</div>
                        <div class="metric-value">{confidence:.2f}%</div>
                        <div class="metric-note">Predicted-class probability</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with metric3:
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="metric-label">MESSAGE LENGTH</div>
                        <div class="metric-value">{len(cleaned_message)}</div>
                        <div class="metric-note">Characters analyzed</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown("#### ◈ CLASS PROBABILITY ANALYSIS")

            prob_col1, prob_col2 = st.columns(2)

            with prob_col1:
                st.markdown(f"**Spam probability:** {spam_probability:.2f}%")
                st.progress(spam_probability / 100)

            with prob_col2:
                st.markdown(f"**Ham probability:** {ham_probability:.2f}%")
                st.progress(ham_probability / 100)

            with st.expander("VIEW TECHNICAL SCAN DETAILS"):
                probability_df = pd.DataFrame({
                    "Category": ["Spam", "Ham"],
                    "Probability (%)": [
                        spam_probability,
                        ham_probability
                    ]
                })

                st.dataframe(
                    probability_df.style.format({
                        "Probability (%)": "{:.2f}%"
                    }),
                    use_container_width=True,
                    hide_index=True
                )

                st.code(
                    f"Model: {type(model).__name__}\n"
                    f"Vectorizer: {type(vectorizer).__name__}\n"
                    f"Input characters: {len(cleaned_message)}\n"
                    f"Predicted class: {prediction}",
                    language="text"
                )

            st.caption(
                "Security note: Predictions are fallible. A high score does "
                "not guarantee correctness, and a legitimate-looking message "
                "can still be malicious."
            )

    st.markdown(
        '<div class="section-heading">◈ Detection Pipeline</div>',
        unsafe_allow_html=True
    )

    step1, step2, step3 = st.columns(3)

    with step1:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-number">STAGE 01</div>
                <div class="feature-title">01 / INGEST</div>
                <div class="feature-description">
                    Receive SMS text for analysis. Empty inputs are rejected.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with step2:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-number">STAGE 02</div>
                <div class="feature-title">02 / PROCESS</div>
                <div class="feature-description">
                    TF-IDF converts message text into numerical features.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with step3:
        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-number">STAGE 03</div>
                <div class="feature-title">03 / CLASSIFY</div>
                <div class="feature-description">
                    Naive Bayes estimates class probabilities and predicts a label.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# PAGE 2 — MODEL ANALYTICS
# =========================================================
elif page == "Model Analytics":

    st.markdown(
        '<div class="section-heading">◈ Model Performance Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Evaluation metrics from the held-out test dataset.
            These are the results exported by your Jupyter notebook.
        </div>
        """,
        unsafe_allow_html=True
    )

    if RESULTS_PATH.exists():
        results = pd.read_csv(RESULTS_PATH)

        required_columns = {"Metric", "Score"}

        if not required_columns.issubset(results.columns):
            st.error(
                "The evaluation CSV must contain Metric and Score columns."
            )
        else:
            metric_lookup = dict(zip(results["Metric"], results["Score"]))
            metric_columns = st.columns(4)

            for column, metric_name in zip(
                metric_columns,
                ["Accuracy", "Precision", "Recall", "F1-score"]
            ):
                with column:
                    score = metric_lookup.get(metric_name)

                    if score is not None and pd.notna(score):
                        st.markdown(
                            f"""
                            <div class="metric-card red">
                                <div class="metric-label">{metric_name.upper()}</div>
                                <div class="metric-value red-text">
                                    {float(score) * 100:.2f}%
                                </div>
                                <div class="metric-note">Test-set score</div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    else:
                        st.markdown(
                            f"""
                            <div class="metric-card">
                                <div class="metric-label">{metric_name.upper()}</div>
                                <div class="metric-value">N/A</div>
                                <div class="metric-note">Metric unavailable</div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            st.markdown("### ◈ METRIC COMPARISON")

            chart_df = results.copy()
            chart_df["Score (%)"] = chart_df["Score"] * 100

            st.bar_chart(
                chart_df.set_index("Metric")[["Score (%)"]],
                color="#ff3030"
            )

            st.markdown("### ◈ RAW EVALUATION RESULTS")

            st.dataframe(
                results.style.format({"Score": "{:.4f}"}),
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### ◈ METRIC GUIDE")

            st.write(
                "**Accuracy:** Overall proportion of correctly classified messages."
            )
            st.write(
                "**Precision:** Among messages predicted as spam, the proportion actually labeled spam."
            )
            st.write(
                "**Recall:** Among actual spam messages, the proportion identified by the model."
            )
            st.write(
                "**F1-score:** The harmonic mean of precision and recall."
            )

    else:
        st.warning(
            "Evaluation results were not found. Run the notebook's "
            "evaluation-results export cell first."
        )


# =========================================================
# PAGE 3 — SYSTEM INFORMATION
# =========================================================
elif page == "System Information":

    st.markdown(
        '<div class="section-heading">◈ System Information</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="section-subtitle">
            Technical overview of the REDLINE SMS classification project.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-number">PROJECT OVERVIEW</div>
            <div class="feature-title">REDLINE / SMS THREAT DETECTION</div>
            <div class="feature-description">
                An educational natural language processing project that
                classifies SMS messages as spam or ham using a supervised
                machine learning model trained on labeled examples.
                <br><br>
                The model is designed for demonstration and learning,
                not as a complete cybersecurity product.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### ◈ TECHNOLOGY STACK")

    technology_df = pd.DataFrame({
        "Technology": [
            "Python",
            "Pandas",
            "Scikit-learn",
            "TF-IDF",
            "Multinomial Naive Bayes",
            "Streamlit",
            "Matplotlib / Seaborn",
            "Joblib"
        ],
        "Role": [
            "Core programming language",
            "Data processing",
            "Model training and evaluation",
            "Text feature extraction",
            "Spam classification",
            "Interactive web interface",
            "Exploratory data visualization",
            "Model serialization"
        ]
    })

    st.dataframe(
        technology_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### ◈ DATASET SOURCE")

    st.write(
        "SMS Spam Collection — a publicly available dataset of labeled SMS messages."
    )

    st.link_button(
        "OPEN UCI DATASET ↗",
        "https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection",
        use_container_width=False
    )

    st.markdown("### ◈ MODEL LIMITATIONS")

    st.warning(
        "The model can produce false positives and false negatives. "
        "It may not recognize new scam tactics, context-dependent meanings, "
        "or malicious links reliably. Never rely on this classifier alone "
        "to decide whether a message is safe."
    )

    st.caption(
        "The interface processes each submitted message for prediction. "
        "This app contains no message-history feature; hosting infrastructure "
        "may have its own logging practices."
    )


# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div class="footer">
        <span>◉ REDLINE</span> &nbsp; / &nbsp; SMS THREAT DETECTION SYSTEM
        <br>
        Built with Python · Scikit-learn · Streamlit
        <br><br>
        MACHINE LEARNING EDUCATION PROJECT — NOT A SECURITY GUARANTEE
    </div>
    """,
    unsafe_allow_html=True
)
