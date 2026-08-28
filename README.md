# ⚡ FastAPI & DevOps Engineering Lab

> **Personal Learning & Reference Laboratory**  
> Comprehensive backend architecture, database engineering, Linux production deployments, automated testing, and CI/CD pipelines built alongside Sanjeev Thiyagarajan's *Python API Development* masterclass.

---

## 🎯 Lab Overview

This repository is an end-to-end engineering laboratory documenting modern Python backend development and core DevOps practices. It covers the full lifecycle of a scalable application—from initial API routing and data validation to relational database modeling, JWT security, server administration on Ubuntu Linux, container orchestration with Docker, automated test suites with Pytest, and CI/CD automation with GitHub Actions.

---

## 🛠️ Technology Stack & Tooling

| Category | Tools & Technologies | Badges |
| :--- | :--- | :--- |
| **Framework & Runtime** | FastAPI, Python 3, Uvicorn (ASGI) | ![Python](https://img.shields.io/badge/Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white) ![Uvicorn](https://img.shields.io/badge/Uvicorn-2C3E50?style=for-the-badge&logo=uvicorn&logoColor=white) |
| **Data Validation** | Pydantic v2, Python Type Hints | ![Pydantic](https://img.shields.io/badge/Pydantic_v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white) |
| **Databases & ORM** | PostgreSQL, SQLAlchemy, `psycopg` | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white) |
| **Database Migrations** | Alembic | ![Alembic](https://img.shields.io/badge/Alembic-6BA539?style=for-the-badge&logo=python&logoColor=white) |
| **Authentication & Security** | OAuth2, JWT Tokens, Passlib / Bcrypt | ![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=JSON%20web%20tokens&logoColor=white) ![OAuth2](https://img.shields.io/badge/OAuth2.0-EB5424?style=for-the-badge&logo=auth0&logoColor=white) |
| **Web Servers & Production** | Gunicorn, NGINX Reverse Proxy, Systemd | ![NGINX](https://img.shields.io/badge/NGINX-009639?style=for-the-badge&logo=nginx&logoColor=white) ![Gunicorn](https://img.shields.io/badge/Gunicorn-499848?style=for-the-badge&logo=gunicorn&logoColor=white) |
| **Linux & Infrastructure** | Ubuntu Server, SSL/HTTPS (Certbot), UFW | ![Ubuntu](https://img.shields.io/badge/Ubuntu_Server-E95420?style=for-the-badge&logo=ubuntu&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black) |
| **Containerization** | Docker, Docker Compose, Docker Hub | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Docker Compose](https://img.shields.io/badge/Docker_Compose-1D63ED?style=for-the-badge&logo=docker&logoColor=white) |
| **Automated Testing** | Pytest, FastAPI TestClient, HTTP Fixtures | ![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white) |
| **CI / CD Pipelines** | GitHub Actions, GitHub Secrets | ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white) |
| **Version Control & API Client** | Git, GitHub, Postman | ![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white) ![Postman](https://img.shields.io/badge/Postman-FF6C37?style=for-the-badge&logo=postman&logoColor=white) |

---

## 📚 Technical Architecture & Curriculum Breakdown

### 1. 🌐 FastAPI Core & REST API Architecture
* **Environment Setup:** Virtual environments (`venv`), dependency management via `pip` / `requirements.txt`.
* **Path Operations & Routing:** Managing HTTP methods (`GET`, `POST`, `PUT`, `DELETE`).
* **Request & Schema Validation:** Data parsing and strict typing via **Pydantic schemas**.
* **CRUD Implementations:** In-memory prototyping transitioning to persistent storage.
* **HTTP Lifecycle & Standards:** Status codes (`201 Created`, `204 No Content`, `404 Not Found`), structured `HTTPException` error handling, and response model filtering.
* **Modular Router Design:** Decoupling routes using `APIRouter` with dedicated prefixes and OpenAPI tags.

### 2. 🗄️ Database Engineering & Raw SQL
* **PostgreSQL Administration:** Schema design, data types, primary keys, and table management via PgAdmin.
* **SQL Query Mastery:** Filtering (`WHERE`, `IN`, `LIKE`), sorting (`ORDER BY`), pagination (`LIMIT`, `OFFSET`), and aggregation.
* **Relational Joins:** Inner joins, left outer joins, and grouping for composite queries.
* **Direct Database Drivers:** Connecting and executing parameterized queries via `psycopg` to prevent SQL injection.

### 3. ⚙️ ORM & Database Modeling (SQLAlchemy)
* **Object-Relational Mapping:** Database session lifecycle and engine setup.
* **Declarative Base Models:** Defining database entities, timestamps, auto-generating columns, and schema definitions.
* **Relational Foreign Keys:** Defining user-post relationships, ownership rules, and cascade behaviors.
* **Pydantic vs. ORM Models:** Serializing complex database objects into structured response schemas.

### 4. 🔐 Authentication, Authorization & Security
* **Password Security:** Cryptographic password hashing using `passlib` and **Bcrypt**.
* **JWT (JSON Web Tokens):** Token generation, asymmetric/symmetric signing, payload encoding, verification, and expiration handling.
* **OAuth2 Password Bearer Flow:** Standard login endpoints accepting `OAuth2PasswordRequestForm`.
* **Route Protection:** Securing endpoints using FastAPI Dependency Injection (`Depends`).
* **Granular Permissions:** Restricting update/delete operations to resource owners.
* **Voting / Like Engine:** Composite primary keys (`user_id`, `post_id`), bidirectional relationships, and vote counting via SQL joins.

### 5. 🔄 Database Migrations (Alembic)
* **Migration Lifecycle:** Setting up Alembic, managing migration scripts, and tracking database schema revisions.
* **Auto-Generating Migrations:** Synchronizing SQLAlchemy models with database tables.
* **Production Schema Evolution:** Running safe database upgrades and rollbacks in production environments.

### 6. 🐧 Linux Server Administration & Production Deployment
* **Ubuntu Server Provisioning:** Package management, user management, and security hardening.
* **Production App Server:** Running ASGI applications with **Gunicorn** managing multiple **Uvicorn worker** processes.
* **Process Daemonization:** Creating **Systemd** service units for background process supervision and auto-restart on reboot.
* **NGINX Reverse Proxy:** Configuring NGINX for reverse proxying, load handling, and header forwarding.
* **Domain & SSL/TLS:** Domain routing, DNS records, and automated SSL certificate generation using **Certbot / Let's Encrypt**.
* **Network Security:** Firewall configuration using **UFW** (ports 80, 443, 22) and CORS (Cross-Origin Resource Sharing) middleware.

### 7. 🐳 Containerization & DevOps (Docker)
* **Container Packaging:** Writing optimized, multi-stage `Dockerfile` configurations.
* **Multi-Container Orchestration:** Using **Docker Compose** to manage interdependent services (FastAPI app + PostgreSQL database container).
* **Storage & Persistence:** Volume bind mounts, named volumes, and environment file isolation.
* **Image Registry:** Building, tagging, and publishing production images to **Docker Hub**.

### 8. 🧪 Automated Testing (Pytest)
* **Testing Fundamentals:** Writing unit and integration test suites with `pytest`.
* **Test Fixtures & Setup:** Configuring `conftest.py` for reusable test dependencies and FastAPI `TestClient`.
* **Database Isolation:** Creating and destroying dedicated testing databases dynamically per test run.
* **Parametrized Testing:** Validating diverse input matrices, edge cases, and custom exception handling.
* **Authenticated Route Testing:** Fixtures simulating authenticated user sessions and JWT tokens.

### 9. 🚀 CI/CD Pipelines (GitHub Actions)
* **Workflow Automation:** Creating automated `.github/workflows` triggered on pushes and pull requests.
* **Automated Pipelines:** Automating dependency caching, linting, and running Pytest test suites against live PostgreSQL service containers.
* **Secrets Management:** Securing production environment variables using **GitHub Secrets**.
* **Automated Deployment:** Building Docker images, pushing to Docker Hub, and automating production deployment rollouts to cloud servers / VMs.

---

## 💻 Local Development Setup

### 1. Clone & Environment Setup
```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

# Create & activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # macOS / Linux
# .venv\Scripts\activate   # Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Development Server
```bash
uvicorn main:app --reload
```

---

## 📖 Interactive API Documentation

Once the development server is running locally, access the real-time interactive API specifications:
* **Interactive Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc Documentation:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)