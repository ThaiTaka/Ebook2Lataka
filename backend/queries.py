from typing import List, Tuple

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import Document, FormulaEntry, User


def count_documents_by_user(session: Session) -> List[Tuple[str, int]]:
    results = (
        session.query(User.username, func.count(Document.id))
        .join(Document, Document.owner_id == User.id)
        .group_by(User.username)
        .all()
    )
    return [(username, int(count)) for username, count in results]


def search_formulas_by_keyword(session: Session, keyword: str) -> List[FormulaEntry]:
    return (
        session.query(FormulaEntry)
        .filter(FormulaEntry.content.ilike(f"%{keyword}%"))
        .all()
    )
