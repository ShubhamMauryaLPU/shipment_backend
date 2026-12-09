# LogiTrack – Python Backend Development Project

## Project overview

Build a complete logistics management backend using Python, FastAPI and MongoDB. Progress from basic Python and REST APIs to production engineering through one continuous project.

**Architecture:** Layer-based architecture (Controller → Service → Repository → Database).

**Roles:** Admin, Customer, Trucker and Operations.

## Technology stack

| Technology | Purpose |
|---|---|
| Python, FastAPI, Uvicorn | Language, REST APIs and ASGI server |
| Pydantic, Pydantic Settings | Validation and configuration |
| MongoDB, PyMongo Async | Database and asynchronous access |
| JWT, Argon2 | Authentication and password hashing |
| Redis, Celery | Caching, rate limiting and background jobs |
| HTTPX, WebSockets | External APIs and real-time communication |
| Pytest | Automated testing |
| Docker, Nginx, Jenkins | Deployment and CI/CD |

## Target folder structure

```text
logitrack-backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── controllers/
│   ├── routes/
│   ├── services/
│   ├── repositories/
│   ├── models/
│   ├── schemas/
│   ├── database/
│   ├── config/
│   ├── dependencies/
│   ├── middlewares/
│   ├── exceptions/
│   ├── constants/
│   ├── utils/
│   ├── workers/
│   └── data/
│       └── shipments.json
├── tests/
├── logs/
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
└── README.md
```

Add `__init__.py` to Python package directories. Keep `.env`, `.venv/` and runtime logs out of Git. Create directories as needed rather than implementing the entire architecture at once.

## Development roadmap

### Phase 1 – Shipment CRUD using JSON
**Level:** Beginner

- [ ] Read shipment records from JSON using `pathlib.Path` and `json.load()`.
- [ ] Implement shipment creation, retrieval, update and deletion.
- [ ] Update shipment status and calculate count and total weight.
- [ ] Return consistent responses and appropriate HTTP status codes.

| Method | Endpoint |
|---|---|
| GET | `/api/v1/shipments` |
| GET | `/api/v1/shipments/{shipment_id}` |
| POST | `/api/v1/shipments` |
| PUT | `/api/v1/shipments/{shipment_id}` |
| PATCH | `/api/v1/shipments/{shipment_id}/status` |
| DELETE | `/api/v1/shipments/{shipment_id}` |

**Learn:** Functions, lists, dictionaries, comprehensions, modules, packages, file handling, JSON, type hints, exceptions and decorators. JSON is temporary learning storage, not a concurrent production database.

### Phase 2 – Filtering, searching and statistics
**Level:** Beginner to intermediate

- [ ] Filter by status and weight range; search by ID, origin and destination.
- [ ] Implement pagination and sorting in both directions.
- [ ] Group shipments by status and calculate count, total and average weight.

Example: `GET /api/v1/shipments?status=pending&min_weight=5&page=1&limit=10&sort=weight&order=desc`

Additional GET endpoints: `/shipments/search`, `/shipments/statistics`, `/shipments/grouped`, `/shipments/heavy` (all under `/api/v1`). Register static routes before `/{shipment_id}`.

**Learn:** Lambda functions, `sorted()`, `map()`, `filter()`, `enumerate()`, generators, dictionary comprehensions and optional parameters.

### Phase 3 – Pydantic and request validation
**Level:** Intermediate

- [ ] Create separate create, update, filter and response schemas.
- [ ] Validate positive weights, required fields and allowed statuses.
- [ ] Learn request bodies, path parameters, query parameters and response models.

**Learn:** Classes, inheritance, type annotations, enums, optional types, generics, class methods and validators.

### Phase 4 – Service and repository layers
**Level:** Intermediate

- [ ] Move business rules into services.
- [ ] Move file operations into repositories.
- [ ] Keep controllers responsible for HTTP handling.
- [ ] Introduce dependency injection and repository abstractions.

Request flow: Client → Router → Controller → Service → Repository → Storage.

**Learn:** OOP, encapsulation, abstraction, composition, abstract classes, protocols and dependency injection.

### Phase 5 – MongoDB integration
**Level:** Intermediate

- [ ] Replace JSON persistence with MongoDB and PyMongo Async.
- [ ] Manage connection lifecycle using FastAPI lifespan.
- [ ] Implement CRUD, indexes, aggregation and pagination.
- [ ] Create collections for users, truckers, shipments, tracking_events and invoices.

**Learn:** Async/await, asynchronous context managers, database drivers and lifecycle management.

### Phase 6 – Authentication and authorization
**Level:** Intermediate to advanced

- [ ] Registration, login, password hashing with Argon2.
- [ ] JWT access and refresh tokens, token expiration and revocation strategy.
- [ ] Role-based access control and ownership checks.
- [ ] Forgot password, reset password and protected endpoints.

| Role | Permissions |
|---|---|
| Admin | Manage system |
| Customer | Create and view own shipments |
| Trucker | View assigned shipments and update tracking |
| Operations | Assign truckers and manage shipments |

**Learn:** Dependencies, decorators, security libraries, datetime, environment variables and custom exceptions.

### Phase 7 – Trucker management and assignment
**Level:** Advanced

- [ ] Create trucker and vehicle management APIs.
- [ ] Select truckers based on availability, capacity, location and shipment requirements.
- [ ] Prevent duplicate or conflicting assignments with atomic operations or transactions where appropriate.
- [ ] Implement `POST /api/v1/shipments/{shipment_id}/assign-trucker`.

**Learn:** Algorithms, sets, sorting, design patterns, transactions and concurrency control.

### Phase 8 – Real-time shipment tracking
**Level:** Advanced

- [ ] Accept location updates and store tracking history.
- [ ] Deliver real-time updates through authenticated WebSockets.
- [ ] Use Redis for cross-process event distribution when needed.

**Learn:** Event loops, async tasks, WebSockets and connection lifecycle.

### Phase 9 – Invoices and notifications
**Level:** Advanced

- [ ] Calculate freight charges using Decimal and configurable tax rules.
- [ ] Generate invoice PDFs and send email notifications.
- [ ] Implement background jobs, retries and idempotency.

**Learn:** Decimal, datetime, file generation, external libraries, queues and scheduling.

### Phase 10 – AI integration
**Level:** Advanced

- [ ] Build a logistics assistant that retrieves authorized shipment details and available truckers.
- [ ] Integrate external AI and voice APIs using HTTPX.
- [ ] Implement structured responses, streaming, retries, timeouts and bounded concurrent calls.
- [ ] Integrate the Python service with a MERN backend.

**Learn:** Async HTTP, streaming, structured AI responses and service-to-service communication.

### Phase 11 – Production readiness
**Level:** Professional

- [ ] Implement caching, rate limiting and structured logging.
- [ ] Centralize exception handling and response formats.
- [ ] Add unit and integration tests using Pytest, fixtures and mocking.
- [ ] Add health checks, security controls and performance profiling.

**Learn:** Testing, mocking, context managers, logging, profiling and advanced typing.

### Phase 12 – Deployment and CI/CD
**Level:** Professional

- [ ] Containerize the backend using Docker.
- [ ] Configure Uvicorn, Nginx and TLS.
- [ ] Create Jenkins CI/CD pipeline with automated testing and deployment.
- [ ] Add health verification, monitoring and rollback procedures.

## Current assignment – Task 001: Shipment CRUD

**Estimated development time:** 4–6 hours (adjust according to learning pace).

Start with the existing controller, route and main application. Follow the implementation order: controller → route → register router in main → test. Refactor to services and repositories in Phase 4.

### Business requirements

| No. | Controller | Requirement |
|---:|---|---|
| 1 | `get_all_shipments()` | Return all shipments |
| 2 | `get_shipment_by_id(shipment_id)` | Return specific shipment |
| 3 | `get_pending_shipments()` | Return pending shipments |
| 4 | `create_shipment()` | Create a shipment |
| 5 | `update_shipment()` | Update an existing shipment |
| 6 | `delete_shipment()` | Delete a shipment |
| 7 | `get_shipment_count()` | Return total count |
| 8 | `get_total_weight()` | Return total weight |

### Response contract

Success (HTTP 200, or 201 for creation):

```json
{
  "status": true,
  "message": "Shipment fetched successfully",
  "data": {}
}
```

Error (HTTP 404 example):

```json
{
  "status": false,
  "message": "Shipment not found",
  "data": null
}
```

The `data` field can be an object, list or null as appropriate. For this custom error envelope, return a `JSONResponse` with the appropriate status code; a default `HTTPException` instead produces a `detail` envelope. Centralize this behavior later.

### Start here – Task 001.1

Implement these functions independently:

```python
def get_all_shipments():
    pass


def get_shipment_by_id(shipment_id: str):
    pass
```

Register:

```http
GET /api/v1/shipments
GET /api/v1/shipments/{shipment_id}
```

Acceptance criteria:

- [ ] Read `app/data/shipments.json` using `Path` and `json.load()` or `json.loads()`.
- [ ] Return all ten existing shipment records from the list endpoint.
- [ ] Return the correct record for `VPL-101`.
- [ ] Return HTTP 404 for an unknown shipment ID.
- [ ] Preserve the response contract.
- [ ] Test both endpoints in Swagger UI at `http://127.0.0.1:8000/docs`.

Run from the project root:

```bash
uvicorn app.main:app --reload
```

## Progress tracker

- [ ] Phase 1 – Shipment CRUD
- [ ] Phase 2 – Filtering and statistics
- [ ] Phase 3 – Pydantic validation
- [ ] Phase 4 – Layered architecture
- [ ] Phase 5 – MongoDB integration
- [ ] Phase 6 – Authentication
- [ ] Phase 7 – Trucker assignment
- [ ] Phase 8 – Real-time tracking
- [ ] Phase 9 – Invoices and notifications
- [ ] Phase 10 – AI integration
- [ ] Phase 11 – Production readiness
- [ ] Phase 12 – Deployment

**Learning workflow:** Implement one task independently, test it, review the code and understand mistakes before moving to the next task. The roadmap targets practical Python backend proficiency, not every possible Python topic.
