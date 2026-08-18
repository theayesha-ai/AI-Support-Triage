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