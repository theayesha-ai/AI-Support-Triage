import streamlit as st
from google import genai
from google.genai import types
from datetime import datetime
import json
import uuid

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="TRIAGE✦AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# SESSION STATE
# ============================================================

if "message" not in st.session_state:
    st.session_state.message = ""

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "ticket_history" not in st.session_state:
    st.session_state.ticket_history = []


# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-star {
    color: #64748b;
}

.live {
    text-align: right;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.live-dot {
    color: #22c55e;
}

.hero {
    text-align: center;
    padding: 55px 10px 45px;
}

.eyebrow {
    display: inline-block;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    opacity: .65;
    padding: 8px 13px;
    border: 1px solid rgba(100,116,139,.25);
    border-radius: 999px;
    margin-bottom: 22px;
}

.hero-title {
    font-size: clamp(42px, 6vw, 76px);
    font-weight: 850;
    line-height: 1;
    letter-spacing: -4px;
}

.hero-subtitle {
    max-width: 680px;
    margin: 24px auto 0;
    font-size: 17px;
    line-height: 1.6;
    opacity: .65;
}

.result-label {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    opacity: .55;
    margin-top: 12px;
}

.result-value {
    font-size: 19px;
    font-weight: 800;
    margin-top: 5px;
}

.result-description {
    font-size: 13px;
    line-height: 1.5;
    opacity: .65;
    margin-top: 5px;
}

.action-box {
    padding: 17px;
    border-radius: 14px;
    background: rgba(100,116,139,.12);
    margin-top: 8px;
}

.action-text {
    font-size: 14px;
    line-height: 1.6;
}

.dashboard-title {
    font-size: 24px;
    font-weight: 800;
    margin: 25px 0 18px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================

left_header, right_header = st.columns([3, 1])

with left_header:
    st.markdown(
        '<div class="brand">TRIAGE<span class="brand-star">✦AI</span></div>',
        unsafe_allow_html=True
    )

with right_header:
    st.markdown(
        '<div class="live"><span class="live-dot">●</span> AI ENGINE LIVE</div>',
        unsafe_allow_html=True
    )

st.divider()


# ============================================================
# HERO
# ============================================================

st.markdown(
    '<div class="hero">',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="eyebrow">AI SUPPORT INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Turn customer chaos<br>into clear action.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Understand the issue. Detect urgency. Route it. '
    'Generate the next move.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# QUICK EXAMPLES
# ============================================================

st.markdown("#### QUICK EXAMPLES")

examples = {
    "Fraud": "Someone hacked my account and I can see transactions I didn't make.",
    "Lost ID": "I lost my identity card.",
    "Wrong Payment": "I made a payment to the wrong person.",
    "Refund": "I need a refund for my purchase.",
    "Login": "I forgot my password and cannot login.",
    "Technical": "The application keeps crashing."
}

example_cols = st.columns(6)

for col, (name, text) in zip(example_cols, examples.items()):

    with col:

        if st.button(
            name,
            key="example_" + name,
            use_container_width=True
        ):

            st.session_state.message = text
            st.session_state.analysis = None
            st.rerun()


st.write("")


# ============================================================
# GEMINI
# ============================================================

def analyze_with_gemini(customer_message):

    try:

        api_key = st.secrets["GEMINI_API_KEY"]

        client = genai.Client(
            api_key=api_key
        )

        prompt = f"""
You are TRIAGE✦AI, an intelligent customer support
triage engine.

Analyze this customer message:

{customer_message}

Return ONLY valid JSON.

Required fields:

issue
urgency
route
risk
sentiment
confidence
escalate
description
action
response

Rules:

Fraud, hacking, unauthorized transactions:
CRITICAL / Security & Fraud Team / High / YES

Lost identity document:
HIGH / Identity & Security Support / High / YES

Wrong payment:
HIGH / Payments & Transactions Team / High / YES

Refund or billing:
HIGH / Billing Support

Login or password:
HIGH / Account Support

Technical problem:
MEDIUM / Technical Support

General request:
LOW / General Support

Confidence must be an integer 0-100.

Return JSON only.
"""

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2
            )
        )

        return json.loads(response.text)

    except Exception as error:

        st.error("Gemini AI connection failed.")
        st.code(str(error))

        return None


# ============================================================
# WORKSPACE
# ============================================================

left, right = st.columns(
    2,
    gap="large"
)


# ============================================================
# CUSTOMER MESSAGE
# ============================================================

with left:

    st.markdown(
        "**CUSTOMER MESSAGE**"
    )

    message = st.text_area(
        "Customer message",
        value=st.session_state.message,
        placeholder="Example: I made a payment to the wrong person...",
        height=220,
        label_visibility="collapsed"
    )

    analyze_button = st.button(
        "Analyze Support Issue →",
        type="primary",
        use_container_width=True
    )

    clear_button = st.button(
        "Clear",
        use_container_width=True
    )


# ============================================================
# CLEAR
# ============================================================

if clear_button:

    st.session_state.message = ""
    st.session_state.analysis = None

    st.rerun()


# ============================================================
# ANALYZE
# ============================================================

if analyze_button:

    if not message.strip():

        st.warning(
            "Please enter a customer message first."
        )

    else:

        st.session_state.message = message

        with st.spinner(
            "TRIAGE✦AI is analyzing..."
        ):

            result = analyze_with_gemini(
                message
            )

        if result:

            st.session_state.analysis = result

            ticket = {
                "id": (
                    "TRIAGE-"
                    + datetime.now().strftime("%Y%m%d")
                    + "-"
                    + uuid.uuid4().hex[:6].upper()
                ),
                "time": datetime.now().strftime(
                    "%d %b %Y • %I:%M %p"
                ),
                "message": message,
                "analysis": result
            }

            st.session_state.ticket_history.insert(
                0,
                ticket
            )


# ============================================================
# AI ANALYSIS
# ============================================================

with right:

    st.markdown(
        "**AI ANALYSIS**"
    )

    result = st.session_state.analysis

    if result is None:

        st.info(
            "Enter a customer message and click "
            "**Analyze Support Issue**."
        )

    else:

        st.markdown(
            '<div class="result-label">ISSUE TYPE</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-value">{result.get("issue", "General Support")}</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-description">{result.get("description", "")}</div>',
            unsafe_allow_html=True
        )

        st.divider()

        st.markdown(
            '<div class="result-label">URGENCY</div>',
            unsafe_allow_html=True
        )

        urgency = str(
            result.get("urgency", "LOW")
        ).upper()

        if urgency == "CRITICAL":
            st.error("🚨 CRITICAL")
        elif urgency == "HIGH":
            st.warning("⚠️ HIGH")
        elif urgency == "MEDIUM":
            st.info("🟡 MEDIUM")
        else:
            st.success("🟢 LOW")

        st.divider()

        st.markdown(
            '<div class="result-label">ROUTE TO</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-value">{result.get("route", "General Support")}</div>',
            unsafe_allow_html=True
        )

        st.divider()

        st.markdown(
            "**ADVANCED SIGNALS**"
        )

        a, b, c = st.columns(3)

        with a:
            st.metric(
                "Risk",
                result.get("risk", "Low")
            )

        with b:
            st.metric(
                "Sentiment",
                result.get("sentiment", "Neutral")
            )

        with c:
            st.metric(
                "Confidence",
                f'{result.get("confidence", 0)}%'
            )

        st.divider()

        st.markdown(
            "**ESCALATION**"
        )

        if str(
            result.get("escalate", "NO")
        ).upper() == "YES":

            st.error(
                "🚨 Immediate escalation recommended."
            )

        else:

            st.success(
                "✓ No immediate escalation required."
            )

        st.markdown(
            '<div class="result-label">RECOMMENDED NEXT MOVE</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="action-box"><div class="action-text">'
            f'{result.get("action", "")}'
            f'</div></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="result-label">SUGGESTED CUSTOMER RESPONSE</div>',
            unsafe_allow_html=True
        )

        st.info(
            result.get("response", "")
        )


# ============================================================
# DASHBOARD
# ============================================================

st.divider()

st.markdown(
    '<div class="dashboard-title">📊 Support Operations Dashboard</div>',
    unsafe_allow_html=True
)

tickets = st.session_state.ticket_history

total = len(tickets)
critical = 0
high = 0
escalated = 0
confidence_sum = 0

for ticket in tickets:

    data = ticket["analysis"]

    urgency = str(
        data.get("urgency", "")
    ).upper()

    if urgency == "CRITICAL":
        critical += 1

    if urgency == "HIGH":
        high += 1

    if str(
        data.get("escalate", "NO")
    ).upper() == "YES":

        escalated += 1

    confidence_sum += int(
        data.get("confidence", 0)
    )

average_confidence = (
    confidence_sum / total
    if total
    else 0
)

d1, d2, d3, d4, d5 = st.columns(5)

with d1:
    st.metric("Total Tickets", total)

with d2:
    st.metric("Critical", critical)

with d3:
    st.metric("High Priority", high)

with d4:
    st.metric("Escalated", escalated)

with d5:
    st.metric(
        "Avg Confidence",
        f"{average_confidence:.0f}%"
    )


# ============================================================
# TICKET HISTORY
# ============================================================

st.markdown(
    '<div class="dashboard-title">🎫 Ticket History</div>',
    unsafe_allow_html=True
)

if not tickets:

    st.info(
        "No tickets created yet."
    )

else:

    for ticket in tickets:

        data = ticket["analysis"]

        with st.expander(
            f'{ticket["id"]} • '
            f'{data.get("issue", "Support")} • '
            f'{data.get("urgency", "LOW")}'
        ):

            st.caption(
                ticket["time"]
            )

            st.markdown(
                "**CUSTOMER MESSAGE**"
            )

            st.write(
                ticket["message"]
            )

            st.markdown(
                "**ISSUE**"
            )

            st.write(
                data.get("issue", "")
            )

            st.markdown(
                "**ROUTE**"
            )

            st.write(
                data.get("route", "")
            )

            st.markdown(
                "**RECOMMENDED NEXT MOVE**"
            )

            st.info(
                data.get("action", "")
            )

            st.markdown(
                "**SUGGESTED CUSTOMER RESPONSE**"
            )

            st.write(
                data.get("response", "")
            )


# ============================================================
# REPORT
# ============================================================

if st.session_state.analysis:

    r = st.session_state.analysis

    report = f"""
TRIAGE✦AI SUPPORT ANALYSIS

Generated:
{datetime.now().strftime("%d %B %Y, %I:%M %p")}

CUSTOMER MESSAGE:
{st.session_state.message}

ISSUE:
{r.get("issue", "")}

URGENCY:
{r.get("urgency", "")}

ROUTE:
{r.get("route", "")}

RISK:
{r.get("risk", "")}

SENTIMENT:
{r.get("sentiment", "")}

CONFIDENCE:
{r.get("confidence", "")}%

ESCALATION:
{r.get("escalate", "")}

DESCRIPTION:
{r.get("description", "")}

RECOMMENDED NEXT MOVE:
{r.get("action", "")}

SUGGESTED CUSTOMER RESPONSE:
{r.get("response", "")}
"""

    st.download_button(
        "📥 Download Analysis Report",
        data=report,
        file_name="triage_ai_report.txt",
        mime="text/plain",
        use_container_width=True
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "TRIAGE✦AI · Built for intelligent support operations"
)