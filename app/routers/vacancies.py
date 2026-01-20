from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.deps.auth import get_current_user
from app.models.user import User
from app.models.vacancy import Vacancy
from app.repositories.vacancies import create_vacancy, delete_vacancy, get_vacancy, list_vacancies
from app.schemas.vacancies import VacancyCreate, VacancyOut, VacancyUpdate

router = APIRouter(prefix="/vacancies", tags=["vacancies"])


@router.post("", response_model=VacancyOut, status_code=201)
def create(data: VacancyCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    v = Vacancy(**data.model_dump(), owner_id=current_user.id)
    return create_vacancy(db, v)


@router.get("", response_model=list[VacancyOut])
def list_(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    city: str | None = None,
    level: str | None = None,
    is_active: bool | None = None,
):
    return list_vacancies(db, skip=skip, limit=limit, city=city, level=level, is_active=is_active)


@router.get("/{vacancy_id}", response_model=VacancyOut)
def get_one(vacancy_id: int, db: Session = Depends(get_db)):
    v = get_vacancy(db, vacancy_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    return v


@router.patch("/{vacancy_id}", response_model=VacancyOut)
def update(
    vacancy_id: int,
    data: VacancyUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    v = get_vacancy(db, vacancy_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    if v.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your vacancy")

    for k, val in data.model_dump(exclude_unset=True).items():
        setattr(v, k, val)

    db.commit()
    db.refresh(v)
    return v


@router.delete("/{vacancy_id}", status_code=204)
def delete(
    vacancy_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    v = get_vacancy(db, vacancy_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vacancy not found")
    if v.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your vacancy")

    delete_vacancy(db, v)
    return None
