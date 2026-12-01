# Django REST Framework Starter Template

A reusable Django REST Framework starter template designed to accelerate backend development. It provides a structured project architecture, custom email-based authentication, JWT security, PostgreSQL integration, environment-based configuration, API documentation and automated testing.

The goal of this template is to provide a reliable foundation for building REST APIs without repeatedly implementing the same core functionality.

---

## 1. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming language |
| Django 6 | Backend framework |
| Django REST Framework | REST API development |
| PostgreSQL | Relational database |
| SimpleJWT | JWT authentication |
| DRF Spectacular | OpenAPI documentation |
| Swagger UI | Interactive API documentation |
| ReDoc | API reference documentation |
| pytest | Automated testing |
| django-environ | Environment variable management |
| Git | Version control |

---

## 2. Features Currently Implemented

### Authentication and Authorization

- Custom user model using email instead of username.
- User registration.
- Email and password login.
- JWT access and refresh tokens.
- JWT token refresh.
- Secure logout using refresh-token blacklisting.
- Authenticated user profile endpoint.
- Password hashing through Django authentication.
- Protected endpoints using DRF permissions.

### Database

- PostgreSQL integration.
- Custom Django user model.
- Database migrations.
- Environment-based database credentials.
- Database connection configuration.

### Environment Configuration

- `.env` for local environment variables.
- `.env.example` as an environment configuration reference.
- `.gitignore` for excluding sensitive and unnecessary files.
- Separate Django settings for:
  - Development
  - Production
  - Base configuration

### API Documentation

- OpenAPI schema generation.
- Swagger UI.
- ReDoc.
- API endpoint descriptions and summaries.
- Authentication endpoint grouping.
- JWT Bearer authentication in Swagger.

### Automated Testing

Authentication tests currently cover:

- Successful user registration.
- Duplicate email rejection.
- Successful login.
- Invalid login credentials.
- Unauthorized profile access.
- Authenticated profile access.
- JWT token refresh.
- Successful logout.
- Rejection of blacklisted refresh tokens.

---

## 3. API Endpoints

Base URL:

`/api/v1/auth/`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register/` | Register a new user |
| POST | `/login/` | Authenticate and obtain JWT tokens |
| POST | `/logout/` | Blacklist refresh token |
| POST | `/token/refresh/` | Generate a new access token |
| GET | `/me/` | Retrieve authenticated user profile |

### API Documentation URLs

| URL | Description |
|---|---|
| `/api/schema/` | OpenAPI schema |
| `/api/docs/` | Swagger UI |
| `/api/redoc/` | ReDoc documentation |

---

## 4. Project Structure

```text
project/
│
├── apps/
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   └── common/
│       ├── migrations/
│       ├── apps.py
│       └── models.py
│
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   │
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tests/
│   ├── __init__.py
│   └── test_auth.py
│
├── .env
├── .env.example
├── .gitignore
├── manage.py
├── openapi.yml
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## 5. Installation and Setup

### Prerequisites

- Python 3.12 or compatible version.
- PostgreSQL.
- Git.
- pip.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_PROJECT_DIRECTORY
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Update `.env` with your own database credentials, Django secret key and other required settings.

Never commit your actual `.env` file.

### Step 5: Configure PostgreSQL

Create a PostgreSQL database and database user.

Update the database settings in `.env` to match your local PostgreSQL configuration.

### Step 6: Apply migrations

```bash
python manage.py migrate
```

### Step 7: Create an administrator

```bash
python manage.py createsuperuser
```

### Step 8: Start the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

---

## 6. Running Automated Tests

Run the complete test suite:

```bash
pytest -v
```

Run authentication tests only:

```bash
pytest tests/test_auth.py -v
```

The test suite uses a separate Django test database. Ensure the configured PostgreSQL test database role has permission to create test databases.

---

## 7. API Documentation

After starting the development server, access:

**Swagger UI**

`http://127.0.0.1:8000/api/docs/`

**ReDoc**

`http://127.0.0.1:8000/api/redoc/`

**OpenAPI Schema**

`http://127.0.0.1:8000/api/schema/`

The OpenAPI specification can also be generated using:

```bash
python manage.py spectacular --file openapi.yml
```

Validate the schema:

```bash
python manage.py spectacular --validate --file openapi.yml
```

---

## 8. Future Features and Development Roadmap

The following features are not all implemented yet. Add them when a project requires them.

### A. Core Backend Improvements

- [ ] Reusable BaseModel with `created_at` and `updated_at`.
- [ ] Standardized API response format.
- [ ] Custom exception handling.
- [ ] Reusable pagination classes.
- [ ] Reusable permission classes.
- [ ] Advanced filtering, searching and ordering.
- [ ] API versioning strategy.
- [ ] Structured logging.

### B. Authentication Improvements

- [ ] Password reset.
- [ ] Email verification.
- [ ] Change password endpoint.
- [ ] Account activation and deactivation.
- [ ] User roles and groups.
- [ ] Role-based access control.
- [ ] Login rate limiting.
- [ ] Account lockout policies where appropriate.

### C. Database and Performance

- [ ] Redis caching.
- [ ] Database query optimization.
- [ ] Database indexing strategy.
- [ ] Database backup and recovery.
- [ ] Connection pooling where appropriate.
- [ ] Soft deletion where required.

### D. Background Processing and Notifications

- [ ] Celery.
- [ ] Celery Beat for scheduled tasks.
- [ ] Redis or another suitable message broker.
- [ ] Email notifications.
- [ ] Background report generation.
- [ ] Task monitoring.

### E. File Storage

- [ ] File upload handling.
- [ ] Image validation and resizing.
- [ ] Cloudinary or AWS S3 integration.
- [ ] Secure file access.

### F. Security

- [ ] Production secret management.
- [ ] CORS configuration.
- [ ] Secure cookie configuration where applicable.
- [ ] HTTPS enforcement.
- [ ] Rate limiting and throttling.
- [ ] Security headers.
- [ ] Dependency vulnerability checks.
- [ ] Permission and authorization tests.

### G. DevOps and Deployment

- [ ] Dockerfile.
- [ ] Docker Compose.
- [ ] Production-ready Gunicorn configuration.
- [ ] Static file handling with WhiteNoise or another suitable solution.
- [ ] GitHub Actions CI/CD.
- [ ] Automated testing during deployment.
- [ ] Deployment to AWS, VPS or another cloud platform.
- [ ] Domain and HTTPS configuration.
- [ ] Monitoring and application health checks.
- [ ] Automated database backups.

### H. Testing and Code Quality

- [ ] Expand unit tests.
- [ ] Integration tests.
- [ ] API permission tests.
- [ ] Factory Boy test factories.
- [ ] Code coverage reports.
- [ ] Ruff linting and formatting.
- [ ] Pre-commit hooks.
- [ ] Continuous integration.

---

## 9. Recommended Development Workflow

When starting a new project using this template:

1. Clone the starter repository.
2. Create a new project-specific GitHub repository.
3. Configure a new `.env` file.
4. Create project-specific Django apps.
5. Define the database models.
6. Create serializers.
7. Implement API views and URLs.
8. Configure permissions.
9. Add API documentation.
10. Write automated tests.
11. Add optional infrastructure such as Redis, Celery and Docker.
12. Configure CI/CD.
13. Deploy the application.

Only introduce optional infrastructure when it provides value to the project.

---

## 10. Important Security Notes

- Never commit `.env` files.
- Never expose Django secret keys or database passwords.
- Use strong, unique secrets in production.
- Use HTTPS in production.
- Keep dependencies updated.
- Do not give production application database users unnecessary privileges.
- Review permissions before exposing API endpoints publicly.

---

## 11. Project Philosophy

This repository is intended to be a reusable backend foundation rather than a complete application.

It provides common backend functionality while allowing each new project to introduce its own business logic and infrastructure.

**Build once. Reuse intelligently. Extend when necessary.**