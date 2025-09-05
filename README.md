# Merger Arbitrage Monitoring System

This repository contains the backend for a complete merger arbitrage monitoring system. The system automatically tracks SEC filings and news for companies in merger deals, analyzes them using AI, and sends real-time alerts to financial professionals.

This initial version of the repository sets up the foundational backend infrastructure.

## Features (Current)

*   **FastAPI Backend**: A robust backend built with Python and FastAPI.
*   **PostgreSQL Database**: A PostgreSQL database to store all application data, with SQLAlchemy as the ORM.
*   **Dockerized Environment**: The entire application stack (backend, database, Redis) is containerized with Docker and orchestrated with Docker Compose for easy setup and deployment.
*   **Asynchronous Task Processing**: Celery is integrated for background task processing, using Redis as a message broker.
*   **SEC EDGAR Integration**: A service to connect to the SEC EDGAR API to fetch company filings.
*   **Periodic Monitoring**: A Celery Beat task that periodically checks for new SEC filings for tracked companies.
*   **RESTful API**: A versioned REST API (`/api/v1`) for interacting with the application.
*   **Testing Suite**: A comprehensive testing suite using `pytest` for the API endpoints.

## Tech Stack

*   **Backend**: Python 3.9, FastAPI, Pydantic
*   **Database**: PostgreSQL
*   **ORM**: SQLAlchemy
*   **Task Queue**: Celery, Redis
*   **Containerization**: Docker, Docker Compose
*   **Dependency Management**: Poetry
*   **Testing**: Pytest

## Directory Structure

```
.
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoint definitions
│   │   ├── core/         # Core application logic (config, celery app)
│   │   ├── crud/         # CRUD operations for database models
│   │   ├── db/           # Database session management and base models
│   │   ├── models/       # SQLAlchemy database models
│   │   ├── schemas/      # Pydantic schemas for data validation
│   │   ├── services/     # Business logic services (e.g., SEC API)
│   │   └── tasks/        # Celery tasks
│   ├── tests/          # Test suite
│   ├── Dockerfile      # Dockerfile for the backend service
│   └── pyproject.toml  # Python project dependencies
├── docker-compose.yml  # Docker Compose file for all services
└── .env                # Environment variable configuration
```

## Getting Started

### Prerequisites

*   Docker
*   Docker Compose

### Installation & Running the Application

1.  **Clone the repository:**
    ```sh
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create an environment file:**
    Create a `.env` file in the root of the project by copying the example below. This file contains the credentials for the PostgreSQL database.

    ```env
    POSTGRES_SERVER=db
    POSTGRES_USER=postgres
    POSTGRES_PASSWORD=postgres
    POSTGRES_DB=app
    ```

3.  **Build and run the application with Docker Compose:**
    This command will build the Docker images and start all the services (backend, database, redis, celery worker, and celery beat).

    ```sh
    docker-compose up -d --build
    ```

The API will be available at `http://localhost:8000`. You can access the interactive API documentation (Swagger UI) at `http://localhost:8000/docs`.

## Running the Tests

To run the tests, you can execute the following command from the root of the project. This will run the tests inside the running `backend` container.

```sh
docker-compose exec backend poetry run pytest
```

## API Endpoints

The following API endpoints are currently available under the `/api/v1` prefix.

### Companies (`/api/v1/companies`)

*   `GET /`: Retrieve a list of companies.
*   `POST /`: Create a new company.
    *   **Body**: `{"name": "string", "cik": "string"}`
*   `GET /{company_id}`: Retrieve a specific company by its ID.
