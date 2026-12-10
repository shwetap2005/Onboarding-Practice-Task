# Task 4 – Parquet Rule Tester

## Overview

Parquet Rule Tester is a full-stack application that allows users to upload Parquet files, preview their contents, apply transformation rules, and download the processed data.

The application uses FastAPI for the backend and React with TypeScript for the frontend.

## Features

- Upload and preview Parquet files.
- Display dataset columns and total row count.
- Filter records using a minimum `quality_score` threshold.
- Rename existing columns.
- Preview transformed data before downloading.
- Download transformed data as a Parquet file.
- Validate invalid, empty, and unsupported files with clear error messages.
- Automated backend and frontend tests.

## Project Structure

```text
Task-4/
├── backend/
│   ├── main.py
│   ├── parquet_service.py
│   ├── create_sample.py
│   ├── sample_variants.parquet
│   ├── test_api.py
│   ├── test_parquet_service.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.ts
├── screenshots/
└── README.md
```

## Technology Stack

**Backend**
- Python 3.11
- FastAPI
- Pandas
- PyArrow
- Pytest
- HTTPX

**Frontend**
- React
- TypeScript
- Vite
- Vitest
- React Testing Library
- CSS

## Setup and Execution

### 1. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
py -3.11 -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the sample Parquet dataset:

```bash
python create_sample.py
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 2. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend application:

http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload a Parquet file and return its contents as JSON. |
| POST | `/apply-rule` | Apply a selected transformation rule and return the result. |
| POST | `/download` | Apply a transformation and download the resulting Parquet file. |

## Supported Transformation Rules

### 1. Quality Score Filter

Filters records where:

```text
quality_score >= threshold
```

### 2. Column Rename

Renames an existing column using the provided old and new column names.

## Testing

### Backend Tests

Run backend tests:

```bash
pytest -v
```

Run tests with coverage:

```bash
pytest -v --cov=parquet_service --cov=main
```

**Latest backend test results:**
- 10 tests passed.
- Overall code coverage: 78%.
- `main.py`: 79% coverage.
- `parquet_service.py`: 77% coverage.

### Frontend Tests

Run frontend tests:

```bash
npm run test:run
```

Build the frontend:

```bash
npm run build
```

**Latest frontend test results:**
- 4 tests passed.
- Production build completed successfully.

## Screenshots

Application screenshots and manual test evidence are available in the `screenshots/` directory.

## Sample Dataset

A synthetic dataset containing 20 sample variant records is generated using Pandas and stored in Parquet format using PyArrow.

No real patient or client data is used.

## Author

Developed as part of the Onboarding Practice Tasks.