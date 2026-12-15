
# AI Marketing Agency
# Author: Amala Elsa Joseph
# Database Management System

import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

DB_NAME = Path(__file__).resolve().parent / "marketing_agency.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS campaigns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_name TEXT NOT NULL,
                business_details TEXT NOT NULL,
                results TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_campaign(business_name, business_details, results):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute("""
            INSERT INTO campaigns (
                business_name,
                business_details,
                results,
                created_at
            )
            VALUES (?, ?, ?, ?)
        """, (
            business_name,
            business_details,
            json.dumps(results, ensure_ascii=False),
            datetime.now(timezone.utc).isoformat()
        ))

        return cursor.lastrowid


def get_campaigns():
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM campaigns
            ORDER BY id DESC
        """).fetchall()

        campaigns = []

        for row in rows:
            campaign = dict(row)
            campaign["results"] = json.loads(campaign["results"])
            campaigns.append(campaign)

        return campaigns


def delete_campaign(campaign_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(
            "DELETE FROM campaigns WHERE id = ?",
            (campaign_id,)
        )


if __name__ == "__main__":
    init_db()
    print("Database created successfully!")
