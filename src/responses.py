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