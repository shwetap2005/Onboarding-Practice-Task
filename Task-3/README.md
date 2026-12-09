# Task 3 – Queue Counts API and React Sidebar

## Overview

This project implements a queue counts dashboard using **FastAPI, SQLite, React, TypeScript, and Vite**.

The backend provides a single API endpoint that calculates counts for four queues. The React frontend displays these counts as badges in a sidebar and allows users to refresh them without reloading the page.

### Queue Categories

1. NBS Queue
2. Blueprint/WES
3. Issue/QC Queue
4. Unlocked Queue

## Project Structure

```text
Task-3/
│
├── backend/
│   ├── tests/
│   ├── .venv/
│   ├── database.py
│   ├── main.py
│   ├── seed.py
│   ├── requirements.txt
│   └── queue.db
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── ...
│   ├── package.json
│   └── vite.config.ts
│
├── screenshots/
│   ├── M1-api-response.png
│   ├── M2-swagger.png
│   ├── M3-dashboard-load.png
│   ├── M4-network-one-call.png
│   ├── M5-blocked-case.png
│   ├── M6-unlocked-case.png
│   ├── M7-completed-case.png
│   ├── M8-empty-database.png
│   ├── M9-backend-error.png
│   ├── M10-backend-recovery.png
│   └── M11-mobile-responsive.png
│
├── README.md
└── TEST-REPORT.md
```

## Technologies Used

### Backend
- Python 3.11
- FastAPI
- Uvicorn
- SQLite
- Pytest
- HTTPX
- pytest-cov

### Frontend
- React
- TypeScript
- Vite
- Vitest
- React Testing Library
- ESLint

## Backend Setup

### 1. Navigate to the backend folder

```bash
cd backend
```

### 2. Create a virtual environment

```bash
py -3.11 -m venv .venv
```

### 3. Activate the virtual environment

Windows CMD:

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Initialize the database

```bash
python database.py
```

### 6. Insert seed data

```bash
python seed.py
```

The seed script inserts 38 sample cases covering both assays, all 11 review statuses, and all four blocked/unlocked combinations.

## Running the Backend

From the backend folder, activate the virtual environment and run:

```bash
python -m uvicorn main:app --reload
```

The backend runs at:

`http://localhost:8000`

### API Endpoint

```http
GET /cases/queue-counts
```

Example response:

```json
{
  "nbs": 7,
  "blueprint_wes": 7,
  "issue_qc": 9,
  "unlocked": 9
}
```

### API Documentation

FastAPI Swagger documentation is available at:

`http://localhost:8000/docs`

## Frontend Setup

Open a separate terminal.

### 1. Navigate to the frontend folder

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Start the development server

```bash
npm run dev
```

The frontend runs at:

`http://localhost:5173`

The backend and frontend must both be running for the dashboard to retrieve queue counts.

## Running Automated Tests

### Backend Tests

Navigate to the backend folder and activate the virtual environment.

Run:

```bash
python -m pytest -v
```

To run tests with coverage:

```bash
python -m pytest --cov=. --cov-report=term-missing
```

### Frontend Tests

Navigate to the frontend folder and run:

```bash
npm test
```

### Frontend Production Build

```bash
npm run build
```

### Frontend Linting

```bash
npm run lint
```

## Queue Count Rules

The four queue counts are calculated independently using the specified database conditions.

| Queue | Conditions |
|---|---|
| NBS | WGS, not blocked, not unlocked, and an eligible review status |
| Blueprint/WES | WES, not blocked, not unlocked, and an eligible review status |
| Issue/QC | Blocked cases with an eligible review status |
| Unlocked | Not blocked, unlocked, and status is neither Completed nor Cancelled |

The backend calculates all four counts using a single SQL query with conditional aggregation.

## Testing and Screenshots

All 11 manual test scenarios were executed.

| Test | Scenario | Screenshot |
|---|---|---|
| M1 | API queue counts response | `screenshots/M1-api-response.png` |
| M2 | Swagger API documentation | `screenshots/M2-swagger.png` |
| M3 | Dashboard initial load | `screenshots/M3-dashboard-load.png` |
| M4 | Single API call on page load | `screenshots/M4-network-one-call.png` |
| M5 | Blocked WGS case | `screenshots/M5-blocked-case.png` |
| M6 | Unlocked WES case | `screenshots/M6-unlocked-case.png` |
| M7 | Completed WGS case | `screenshots/M7-completed-case.png` |
| M8 | Empty database | `screenshots/M8-empty-database.png` |
| M9 | Backend failure handling | `screenshots/M9-backend-error.png` |
| M10 | Backend recovery | `screenshots/M10-backend-recovery.png` |
| M11 | Mobile responsive layout | `screenshots/M11-mobile-responsive.png` |

Refer to `TEST-REPORT.md` for detailed expected and actual results.

## Assumptions

- SQLite stores Boolean values as `0` (False) and `1` (True).
- All seed records contain made-up case data.
- The database is initialized before running the seed script.
- The frontend expects the backend API to run on `http://localhost:8000`.
- CORS is enabled for the frontend origin `http://localhost:5173`.
- All four queue counts are returned as integers, including zero when no records match.
- Queue counts are calculated independently according to the specified conditions.
- Database modifications for manual tests M5–M8 were performed using small Python scripts.
- The database backup created before M8 was restored after the empty-database test.

## Notes

- The SQLite database file is generated locally and should not be committed to Git.
- The virtual environment and `node_modules` directory should not be committed.
- Run the backend and frontend in separate terminals.
- The project uses made-up data for demonstrating queue count functionality.
