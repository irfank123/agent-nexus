from sqlalchemy.orm import Session

from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


class CRUDCompany:
    def get(self, db: Session, id: int):
        return db.query(Company).filter(Company.id == id).first()

    def get_by_cik(self, db: Session, *, cik: str):
        return db.query(Company).filter(Company.cik == cik).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100):
        return db.query(Company).offset(skip).limit(limit).all()

    def create(self, db: Session, *, obj_in: CompanyCreate):
        db_obj = Company(name=obj_in.name, cik=obj_in.cik)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, *, db_obj: Company, obj_in: CompanyUpdate):
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def remove(self, db: Session, *, id: int):
        obj = db.query(Company).get(id)
        db.delete(obj)
        db.commit()
        return obj


company = CRUDCompany()
