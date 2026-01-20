from pydantic import BaseModel


class VacancyCreate(BaseModel):
    title: str
    description: str
    city: str | None = None
    level: str | None = None
    salary_from: int | None = None
    salary_to: int | None = None
    is_active: bool = True


class VacancyUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    city: str | None = None
    level: str | None = None
    salary_from: int | None = None
    salary_to: int | None = None
    is_active: bool | None = None


class VacancyOut(BaseModel):
    id: int
    title: str
    description: str
    city: str | None
    level: str | None
    salary_from: int | None
    salary_to: int | None
    is_active: bool
    owner_id: int

    class Config:
        from_attributes = True
