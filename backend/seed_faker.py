from __future__ import annotations

from random import randint

from faker import Faker

from app.database import SessionLocal
from app.models import Document, User


fake = Faker()


def seed_users_with_documents() -> None:
    session = SessionLocal()

    try:
        for _ in range(50):
            user = User(
                username=fake.unique.user_name(),
                email=fake.unique.email(),
                full_name=fake.name(),
            )
            session.add(user)
            session.flush()

            document_count = randint(2, 5)
            for _ in range(document_count):
                document = Document(
                    owner_id=user.id,
                    title=fake.sentence(nb_words=6),
                    description=fake.text(max_nb_chars=200),
                )
                session.add(document)

        session.commit()
        print("Seeded 50 users and random documents.")
    except Exception as error:
        session.rollback()
        print(f"Seed faker failed: {error}")
    finally:
        session.close()


if __name__ == "__main__":
    seed_users_with_documents()
