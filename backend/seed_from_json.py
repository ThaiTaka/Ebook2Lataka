from __future__ import annotations

import json
import random
from pathlib import Path

from app.database import SessionLocal
from app.models import Document, FormulaEntry


DATA_PATH = Path(__file__).with_name("data.json")


def seed_formulas_from_json() -> None:
    session = SessionLocal()

    try:
        documents = session.query(Document.id).all()
        if not documents:
            print("No documents found. Seed documents before formula entries.")
            return

        document_ids = [row[0] for row in documents]
        payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))

        for item in payload:
            formula = FormulaEntry(
                document_id=random.choice(document_ids),
                content=item.get("latex_content", ""),
            )
            session.add(formula)

        session.commit()
        print("Seeded formula entries from data.json.")
    except Exception as error:
        session.rollback()
        print(f"Seed from json failed: {error}")
    finally:
        session.close()


if __name__ == "__main__":
    seed_formulas_from_json()
