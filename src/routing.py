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