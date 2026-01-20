from sqlalchemy import Select, select
from sqlalchemy.orm import Session

from app.models.vacancy import Vacancy


def create_vacancy(db: Session, vacancy: Vacancy) -> Vacancy:
    db.add(vacancy)
    db.commit()
    db.refresh(vacancy)
    return vacancy


def get_vacancy(db: Session, vacancy_id: int) -> Vacancy | None:
    return db.get(Vacancy, vacancy_id)


def build_list_query(
    city: str | None,
    level: str | None,
    is_active: bool | None,
) -> Select:
    q = select(Vacancy)
    if city:
        q = q.where(Vacancy.city == city)
    if level:
        q = q.where(Vacancy.level == level)
    if is_active is not None:
        q = q.where(Vacancy.is_active == is_active)
    return q.order_by(Vacancy.id.desc())


def list_vacancies(db: Session, *, skip: int, limit: int, city: str | None, level: str | None, is_active: bool | None):
    q = build_list_query(city, level, is_active).offset(skip).limit(limit)
    return db.execute(q).scalars().all()


def delete_vacancy(db: Session, v: Vacancy) -> None:
    db.delete(v)
    db.commit()
