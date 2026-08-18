import sqlite3

DB_NAME = "triage_ai.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_database():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            ticket_id TEXT UNIQUE,

            timestamp TEXT,

            customer_message TEXT,

            issue TEXT,

            urgency TEXT,

            route TEXT,

            risk TEXT,

            sentiment TEXT,

            confidence INTEGER,

            escalate TEXT,

            description TEXT,

            action TEXT,

            response TEXT,

            status TEXT DEFAULT 'Open'

        )
    """)

    conn.commit()

    conn.close()


def save_ticket(ticket):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tickets (
            ticket_id,
            timestamp,
            customer_message,
            issue,
            urgency,
            route,
            risk,
            sentiment,
            confidence,
            escalate,
            description,
            action,
            response,
            status
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        ticket["ticket_id"],
        ticket["timestamp"],
        ticket["message"],
        ticket["issue"],
        ticket["urgency"],
        ticket["route"],
        ticket["risk"],
        ticket["sentiment"],
        ticket["confidence"],
        ticket["escalate"],
        ticket["description"],
        ticket["action"],
        ticket["response"],
        ticket["status"]

    ))

    conn.commit()

    conn.close()


def get_all_tickets():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tickets
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def update_ticket_status(ticket_id, status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status = ?
        WHERE ticket_id = ?
    """, (
        status,
        ticket_id
    ))

    conn.commit()

    conn.close()