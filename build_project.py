from pathlib import Path

ROOT = Path(__file__).parent

# ---------------------------------------------------------
# FOLDERS
# ---------------------------------------------------------

(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "knowledge_base").mkdir(exist_ok=True)

# ---------------------------------------------------------
# APP
# ---------------------------------------------------------

app = '''
import streamlit as st
import pandas as pd

from src.classifier import classify_ticket
from src.sentiment import analyze_sentiment
from src.routing import route_ticket
from src.responses import generate_response
from src.ticket_store import save_ticket, load_tickets
from src.knowledge_base import add_pdf, search_knowledge


st.set_page_config(
    page_title="TRIAGE AI",
    page_icon="✦",
    layout="wide"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: Inter, sans-serif;
}

.stApp {
    background: #f7f7f5;
    color: #151515;
}

.block-container {
    max-width: 1200px;
    padding-top: 25px;
}

.logo {
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -1px;
}

.logo span {
    color: #7357ff;
}

.status {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 30px;
    background: #eaf8ef;
    color: #188542;
    font-size: 12px;
    font-weight: 700;
}

.hero {
    text-align: center;
    padding: 55px 10px 35px;
}

.badge {
    display: inline-block;
    background: #eeeaff;
    color: #674ee9;
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

.hero h1 {
    font-size: 54px;
    line-height: 1;
    letter-spacing: -4px;
    margin: 20px 0 15px;
}

.hero p {
    color: #777;
    font-size: 16px;
}

.card {
    background: white;
    border: 1px solid #e7e7e3;
    border-radius: 18px;
    padding: 20px;
}

.label {
    color: #888;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric {
    font-size: 25px;
    font-weight: 800;
    margin-top: 5px;
}

.ai-box {
    background: #171717;
    color: white;
    border-radius: 20px;
    padding: 25px;
    line-height: 1.7;
}

.ticket {
    background: white;
    border: 1px solid #e5e5e5;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

c1, c2 = st.columns([4, 1])

with c1:
    st.markdown(
        '<div class="logo">TRIAGE<span>✦</span>AI</div>',
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        '<div class="status">● AI ENGINE LIVE</div>',
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# NAVIGATION
# ---------------------------------------------------------

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Triage",
        "Analytics",
        "Ticket History",
        "Knowledge Base"
    ]
)


# =========================================================
# TRIAGE
# =========================================================

if page == "Triage":

    st.markdown("""
    <div class="hero">
        <div class="badge">AI SUPPORT INTELLIGENCE</div>

        <h1>
        Turn customer chaos<br>
        into clear action.
        </h1>

        <p>
        Understand the issue. Detect urgency. Route it.
        Generate the next move.
        </p>
    </div>
    """, unsafe_allow_html=True)

    message = st.text_area(
        "CUSTOMER MESSAGE",
        placeholder="Example: Someone hacked my account and I can see transactions I didn't make...",
        height=150
    )

    if st.button(
        "✦ ANALYZE TICKET",
        type="primary",
        use_container_width=True
    ):

        if not message.strip():

            st.warning(
                "Please enter a customer message."
            )

        else:

            result = classify_ticket(message)

            sentiment = analyze_sentiment(
                message
            )

            route = route_ticket(
                result["category"],
                result["priority"],
                sentiment
            )

            knowledge = search_knowledge(
                message
            )

            response = generate_response(
                message,
                result["category"],
                result["priority"],
                sentiment,
                knowledge
            )

            save_ticket({

                "message": message,

                "category":
                    result["category"],

                "priority":
                    result["priority"],

                "sentiment":
                    sentiment,

                "confidence":
                    round(
                        result["confidence"],
                        2
                    ),

                "route":
                    route,

                "response":
                    response
            })


            st.divider()


            # METRICS

            a, b, c, d = st.columns(4)

            with a:
                st.markdown(
                    f"""
                    <div class="card">
                    <div class="label">
                    Intent
                    </div>
                    <div class="metric">
                    {result["category"]}
                    </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with b:
                st.markdown(
                    f"""
                    <div class="card">
                    <div class="label">
                    Priority
                    </div>
                    <div class="metric">
                    {result["priority"]}
                    </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with c:
                st.markdown(
                    f"""
                    <div class="card">
                    <div class="label">
                    Sentiment
                    </div>
                    <div class="metric">
                    {sentiment}
                    </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with d:
                st.markdown(
                    f"""
                    <div class="card">
                    <div class="label">
                    Confidence
                    </div>
                    <div class="metric">
                    {result["confidence"]:.1f}%
                    </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            st.write("")


            st.success(
                f"🎯 Recommended action: {route}"
            )


            st.subheader(
                "✦ AI-GENERATED RESPONSE"
            )

            st.markdown(
                f"""
                <div class="ai-box">
                {response}
                </div>
                """,
                unsafe_allow_html=True
            )


            if knowledge:

                st.subheader(
                    "📚 KNOWLEDGE BASE MATCH"
                )

                for item in knowledge:

                    st.write(
                        "•",
                        item
                    )


# =========================================================
# ANALYTICS
# =========================================================

elif page == "Analytics":

    st.title("📊 Analytics")

    tickets = load_tickets()

    if not tickets:

        st.info(
            "Analyze tickets to populate analytics."
        )

    else:

        df = pd.DataFrame(
            tickets
        )

        a, b, c, d = st.columns(4)

        a.metric(
            "TOTAL TICKETS",
            len(df)
        )

        b.metric(
            "CRITICAL",
            int(
                (df["priority"] == "CRITICAL").sum()
            )
        )

        c.metric(
            "HIGH",
            int(
                (df["priority"] == "HIGH").sum()
            )
        )

        d.metric(
            "AVG CONFIDENCE",
            f'{df["confidence"].mean():.1f}%'
        )

        st.divider()

        st.subheader(
            "Tickets by Intent"
        )

        st.bar_chart(
            df["category"].value_counts()
        )

        st.subheader(
            "Customer Sentiment"
        )

        st.bar_chart(
            df["sentiment"].value_counts()
        )


# =========================================================
# HISTORY
# =========================================================

elif page == "Ticket History":

    st.title(
        "🎫 Ticket History"
    )

    tickets = load_tickets()

    if not tickets:

        st.info(
            "No tickets analyzed yet."
        )

    else:

        df = pd.DataFrame(
            tickets
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# KNOWLEDGE BASE
# =========================================================

elif page == "Knowledge Base":

    st.title(
        "📚 Knowledge Base"
    )

    st.write(
        "Upload company policies, FAQs or support documents."
    )

    uploaded = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded:

        count = add_pdf(
            uploaded
        )

        if count:

            st.success(
                f"Successfully indexed {count} PDF sections."
            )

        else:

            st.error(
                "Could not extract text from this PDF."
            )

    st.divider()

    st.caption(
        "Documents are stored locally inside knowledge_base/."
    )


st.markdown(
    """
    <br><br>
    <center>
    <small>
    TRIAGE✦AI · Built for intelligent support operations
    </small>
    </center>
    """,
    unsafe_allow_html=True
)
'''

(ROOT / "app.py").write_text(
    app.strip(),
    encoding="utf-8"
)


# =========================================================
# CLASSIFIER
# =========================================================

classifier = '''
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


DATA = [

("I cannot login to my account", "Account"),
("I forgot my password", "Account"),
("My account is locked", "Account"),
("Someone hacked my account", "Account"),
("Someone accessed my account", "Account"),

("I was charged twice", "Billing"),
("My payment failed", "Billing"),
("There is an incorrect charge", "Billing"),
("I have a billing problem", "Billing"),

("The application keeps crashing", "Technical"),
("The website is not loading", "Technical"),
("I am getting an error", "Technical"),
("The app is very slow", "Technical"),

("Where is my order", "Shipping"),
("My package has not arrived", "Shipping"),
("My delivery is delayed", "Shipping"),
("I want to track my shipment", "Shipping"),

("I want a refund", "Refund"),
("Please return my money", "Refund"),
("My refund has not arrived", "Refund"),
("Can I get my money back", "Refund")

]


def clean(text):

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9\\s]",
        " ",
        text
    )

    text = re.sub(
        r"\\s+",
        " ",
        text
    )

    return text.strip()


texts = [
    item[0]
    for item in DATA
]

labels = [
    item[1]
    for item in DATA
]


vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    max_features=3000
)


X = vectorizer.fit_transform(
    [
        clean(text)
        for text in texts
    ]
)


model = LogisticRegression(
    max_iter=1500
)

model.fit(
    X,
    labels
)


def classify_ticket(text):

    lower = text.lower()

    critical = [
        "hacked",
        "hack",
        "fraud",
        "stolen",
        "money missing",
        "security breach",
        "urgent",
        "emergency"
    ]

    high = [
        "failed",
        "crash",
        "locked",
        "blocked",
        "missing",
        "not working",
        "error",
        "charged twice"
    ]

    if any(
        word in lower
        for word in critical
    ):

        priority = "CRITICAL"

    elif any(
        word in lower
        for word in high
    ):

        priority = "HIGH"

    else:

        priority = "NORMAL"


    features = vectorizer.transform(
        [clean(text)]
    )

    category = model.predict(
        features
    )[0]

    confidence = max(
        model.predict_proba(
            features
        )[0]
    ) * 100


    return {
        "category": category,
        "priority": priority,
        "confidence": confidence
    }
'''

(ROOT / "src" / "classifier.py").write_text(
    classifier.strip(),
    encoding="utf-8"
)


# =========================================================
# SENTIMENT
# =========================================================

sentiment = '''
def analyze_sentiment(text):

    text = text.lower()

    angry = [
        "terrible",
        "worst",
        "angry",
        "furious",
        "useless",
        "hate",
        "ridiculous",
        "frustrated",
        "hacked",
        "fraud"
    ]

    positive = [
        "thank you",
        "thanks",
        "great",
        "good",
        "awesome",
        "happy"
    ]

    if any(
        word in text
        for word in angry
    ):

        return "ANGRY"

    if any(
        word in text
        for word in positive
    ):

        return "POSITIVE"

    return "NEUTRAL"
'''

(ROOT / "src" / "sentiment.py").write_text(
    sentiment.strip(),
    encoding="utf-8"
)


# =========================================================
# ROUTING
# =========================================================

routing = '''
def route_ticket(
    category,
    priority,
    sentiment
):

    if priority == "CRITICAL":

        if category == "Account":

            return "Security Team"

        return "Priority Response Team"


    if sentiment == "ANGRY":

        return "Senior Support Agent"


    routes = {

        "Billing":
            "Billing Team",

        "Technical":
            "Technical Team",

        "Shipping":
            "Logistics Team",

        "Refund":
            "Refunds Team",

        "Account":
            "Account Support Team"
    }


    return routes.get(
        category,
        "General Support"
    )
'''

(ROOT / "src" / "routing.py").write_text(
    routing.strip(),
    encoding="utf-8"
)


# =========================================================
# RESPONSES
# =========================================================

responses = '''
def generate_response(
    query,
    category,
    priority,
    sentiment,
    knowledge
):

    base = {

        "Account":
        "We understand that you're experiencing an account-related issue. Please secure your account and reset your credentials. Our support team can investigate unauthorized activity.",

        "Billing":
        "We understand your billing concern. Please provide the relevant transaction details so our team can investigate the charge.",

        "Technical":
        "We understand that you're experiencing a technical issue. Please try refreshing the application and checking your connection. If the issue continues, please share the error details.",

        "Shipping":
        "We understand your delivery concern. Please check the latest tracking information. Our logistics team can investigate further.",

        "Refund":
        "We understand your refund request. Please provide your order or transaction details so we can review the refund status."
    }


    response = base.get(
        category,
        "Thank you for contacting support. Our team will review your request."
    )


    if priority == "CRITICAL":

        response += (
            " This request should be escalated immediately."
        )

    elif priority == "HIGH":

        response += (
            " This request has been prioritized for faster review."
        )


    if sentiment == "ANGRY":

        response += (
            " We also understand your frustration and appreciate your patience."
        )


    return response
'''

(ROOT / "src" / "responses.py").write_text(
    responses.strip(),
    encoding="utf-8"
)


# =========================================================
# TICKET DATABASE
# =========================================================

ticket_store = '''
import json

from pathlib import Path


FILE = Path(
    "data/tickets.json"
)


FILE.parent.mkdir(
    exist_ok=True
)


def load_tickets():

    if not FILE.exists():

        return []

    try:

        return json.loads(
            FILE.read_text(
                encoding="utf-8"
            )
        )

    except Exception:

        return []


def save_ticket(ticket):

    tickets = load_tickets()

    tickets.append(
        ticket
    )

    FILE.write_text(
        json.dumps(
            tickets,
            indent=2
        ),
        encoding="utf-8"
    )
'''

(ROOT / "src" / "ticket_store.py").write_text(
    ticket_store.strip(),
    encoding="utf-8"
)


# =========================================================
# KNOWLEDGE BASE
# =========================================================

knowledge = '''
from pathlib import Path


KB = Path(
    "knowledge_base"
)


KB.mkdir(
    exist_ok=True
)


def add_pdf(uploaded_file):

    try:

        import PyPDF2

        reader = PyPDF2.PdfReader(
            uploaded_file
        )

        count = 0

        for page in reader.pages:

            text = page.extract_text()

            if text:

                path = KB / (
                    f"document_{count}.txt"
                )

                path.write_text(
                    text,
                    encoding="utf-8"
                )

                count += 1

        return count

    except Exception:

        return 0


def search_knowledge(query):

    results = []

    words = set(
        query.lower().split()
    )


    for file in KB.glob(
        "*.txt"
    ):

        text = file.read_text(
            encoding="utf-8"
        )

        score = sum(
            word in text.lower()
            for word in words
        )

        if score > 0:

            results.append(
                text[:500].replace(
                    "\\n",
                    " "
                )
            )


    return results[:3]
'''

(ROOT / "src" / "knowledge_base.py").write_text(
    knowledge.strip(),
    encoding="utf-8"
)


# =========================================================
# INIT
# =========================================================

(ROOT / "src" / "__init__.py").write_text(
    "",
    encoding="utf-8"
)


# =========================================================
# REQUIREMENTS
# =========================================================

requirements = """streamlit
pandas
scikit-learn
PyPDF2
"""

(ROOT / "requirements.txt").write_text(
    requirements,
    encoding="utf-8"
)


# =========================================================
# README
# =========================================================

readme = """# TRIAGE AI

AI-powered customer support triage platform.

Features:
- NLP ticket classification
- Priority detection
- Sentiment analysis
- Smart routing
- AI response assistance
- Ticket history
- Analytics
- PDF knowledge base

## Run

pip install -r requirements.txt

streamlit run app.py
"""

(ROOT / "README.md").write_text(
    readme,
    encoding="utf-8"
)


print()
print("======================================")
print("       TRIAGE AI V2 CREATED")
print("======================================")
print()
print("No old app.py is being used.")
print("All project files were rebuilt.")
print()
print("NEXT COMMAND:")
print("pip install -r requirements.txt")
print()
print("THEN:")
print("streamlit run app.py")
print()