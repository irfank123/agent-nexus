from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings
from app.schemas.company import CompanyCreate
from tests.utils.company import create_random_company, random_cik, random_lower_string

def test_create_company(client: TestClient, db: Session):
    data = {"name": "Test Corp", "cik": "1234567890"}
    response = client.post(f"{settings.API_V1_STR}/companies/", json=data)
    assert response.status_code == 200
    content = response.json()
    assert content["name"] == data["name"]
    assert content["cik"] == data["cik"]
    assert "id" in content

def test_create_company_existing_cik(client: TestClient, db: Session):
    company = create_random_company(db)
    data = {"name": random_lower_string(), "cik": company.cik}
    response = client.post(f"{settings.API_V1_STR}/companies/", json=data)
    assert response.status_code == 400
    content = response.json()
    assert "already exists" in content["detail"]

def test_read_company(client: TestClient, db: Session):
    company = create_random_company(db)
    response = client.get(f"{settings.API_V1_STR}/companies/{company.id}")
    assert response.status_code == 200
    content = response.json()
    assert content["name"] == company.name
    assert content["cik"] == company.cik
    assert content["id"] == company.id

def test_read_company_not_found(client: TestClient, db: Session):
    response = client.get(f"{settings.API_V1_STR}/companies/99999")
    assert response.status_code == 404
    content = response.json()
    assert content["detail"] == "Company not found"

def test_read_companies(client: TestClient, db: Session):
    create_random_company(db)
    create_random_company(db)
    response = client.get(f"{settings.API_V1_STR}/companies/")
    assert response.status_code == 200
    content = response.json()
    assert len(content) >= 2
