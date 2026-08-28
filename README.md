# ⚡ FastAPI & DevOps Learning Lab

> **Personal Learning Repository**  
> Hands-on code and reference implementations built while completing the comprehensive Python API Development course by Sanjeev Thiyagarajan.

---

## 🎯 Scope of the Lab

This repository documents my end-to-end learning journey covering modern Python backend engineering, database management, automated testing, and core DevOps workflows.

---

## 🛠️ Tech Stack & Tooling

| Category | Technologies | Badges |
| :--- | :--- | :--- |
| **Framework & Server** | FastAPI, Uvicorn, Python 3 | ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white) ![Uvicorn](https://img.shields.io/badge/Uvicorn-2C3E50?style=for-the-badge&logo=uvicorn&logoColor=white) |
| **Data Validation** | Pydantic v2 | ![Pydantic](https://img.shields.io/badge/Pydantic_v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white) |
| **Database & ORM** | PostgreSQL, SQLAlchemy | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white) |
| **Migrations** | Alembic | ![Alembic](https://img.shields.io/badge/Alembic-6BA539?style=for-the-badge&logo=python&logoColor=white) |
| **Auth & Security** | JWT, OAuth2, Bcrypt | ![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=JSON%20web%20tokens&logoColor=white) ![OAuth2](https://img.shields.io/badge/OAuth2.0-EB5424?style=for-the-badge&logo=auth0&logoColor=white) |
| **Testing** | Pytest | ![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white) |
| **Containers & OS** | Docker, Docker Compose, Linux | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white) |
| **CI / CD** | GitHub Actions | ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white) |
| **Version Control** | Git, GitHub | ![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white) ![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white) |

---

## 📚 Topics & Architecture Covered

### 1. REST API Architecture
- Core HTTP methods (`GET`, `POST`, `PUT`, `DELETE`) and routing
- Path & query parameter validation
- Request body parsing and schema definition using **Pydantic**
- Response serialization and standard HTTP status code handling
- Clean project structure using FastAPI `APIRouter`

### 2. Database Engineering & ORM
- PostgreSQL setup and raw SQL execution (`psycopg`)
- Object-Relational Mapping (ORM) with **SQLAlchemy**
- Relational schema design (Foreign keys, one-to-many relationships)
- Schema version control and database migrations using **Alembic**

### 3. Authentication & Security
- User registration and password hashing (**Bcrypt**)
- **JWT token** creation, signing, validation, and expiration
- Protected routes and dependency injection (`Depends`)
- Resource ownership validation and permission logic

### 4. Automated Testing
- Unit and integration testing with **Pytest**
- Setting up isolated test databases and client fixtures
- Testing public and authenticated endpoint flows

### 5. Docker & Beginner DevOps
- Writing multi-stage `Dockerfile` for Python backend applications
- Multi-container orchestration with **Docker Compose** (API + PostgreSQL)
- Environment variable security and `.env` handling

### 6. CI/CD & GitHub Actions
- Continuous Integration pipeline configuration
- Automated test runs and build checks on pull requests / pushes
- Automated deployment workflows

---

## ⚙️ Running Locally

```bash
# 1. Activate virtual environment
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start development server
uvicorn main:app --reload