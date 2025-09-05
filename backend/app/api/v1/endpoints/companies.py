from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.get("/", response_model=List[schemas.Company])
def read_companies(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
):
    """
    Retrieve companies.
    """
    companies = crud.company.get_multi(db, skip=skip, limit=limit)
    return companies


@router.post("/", response_model=schemas.Company)
def create_company(
    *,
    db: Session = Depends(deps.get_db),
    company_in: schemas.CompanyCreate,
):
    """
    Create new company.
    """
    company = crud.company.get_by_cik(db, cik=company_in.cik)
    if company:
        raise HTTPException(
            status_code=400,
            detail="The company with this CIK already exists in the system.",
        )
    company = crud.company.create(db=db, obj_in=company_in)
    return company


@router.get("/{company_id}", response_model=schemas.Company)
def read_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: int,
):
    """
    Get company by ID.
    """
    company = crud.company.get(db, id=company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
