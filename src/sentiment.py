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