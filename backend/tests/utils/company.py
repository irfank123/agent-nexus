from sqlalchemy.orm import Session
from app import crud, schemas
from app.models.company import Company
import random
import string

def random_lower_string() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=32))

def random_cik() -> str:
    return str(random.randint(1000000000, 9999999999))

def create_random_company(db: Session) -> Company:
    cik = random_cik()
    name = random_lower_string()
    company_in = schemas.CompanyCreate(name=name, cik=cik)
    return crud.company.create(db=db, obj_in=company_in)
