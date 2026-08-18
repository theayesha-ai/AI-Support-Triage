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
        r"[^a-zA-Z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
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