import uuid

from app.database import SessionLocal
from app.models import Document, FormulaEntry, User


def seed_data() -> None:
    session = SessionLocal()

    try:
        user = User(
            id=uuid.uuid4(),
            username="demo_user",
            email="demo_user@example.com",
            full_name="Demo User",
        )
        document = Document(
            id=uuid.uuid4(),
            owner=user,
            title="Sample Document",
            description="Seeded document for testing.",
        )
        formula_entry = FormulaEntry(
            id=uuid.uuid4(),
            document=document,
            content="E = mc^2",
        )

        session.add(user)
        session.add(document)
        session.add(formula_entry)
        session.commit()
        print("Seed data created successfully.")
    except Exception as error:
        session.rollback()
        print(f"Seed failed: {error}")
    finally:
        session.close()


if __name__ == "__main__":
    seed_data()
