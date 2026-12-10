# Task 4 – Test Report

## 1. Backend Automated Testing

**Testing Framework:** Pytest  
**Coverage Tool:** pytest-cov

| Test ID | Test Case | Expected Result | Status |
|---|---|---|---|
| BE-01 | Upload valid Parquet file | Records returned as JSON. | PASS |
| BE-02 | Upload empty Parquet file | Clear empty-file validation error. | PASS |
| BE-03 | Upload non-Parquet file | Clear invalid-file error. | PASS |
| BE-04 | Filter with zero matching rows | Empty result returned successfully. | PASS |
| BE-05 | Rename nonexistent column | Clear column-not-found error. | PASS |
| BE-06 | Download transformed Parquet file | Downloaded file opens successfully using Pandas. | PASS |
| BE-07 | Filter records by quality score | Only matching records returned. | PASS |
| BE-08 | Filter with threshold returning zero rows | Result contains zero rows. | PASS |
| BE-09 | Rename existing column | Column renamed successfully. | PASS |
| BE-10 | Rename missing column | ValueError raised. | PASS |

### Backend Test Results

- Total tests: 10
- Passed: 10
- Failed: 0
- Overall code coverage: 78%
- `main.py`: 79%
- `parquet_service.py`: 77%

Command:

```bash
pytest -v --cov=parquet_service --cov=main
```

## 2. Frontend Automated Testing

**Testing Framework:** Vitest  
**Testing Library:** React Testing Library

| Test ID | Test Case | Expected Result | Status |
|---|---|---|---|
| FE-01 | Render application heading | Heading displayed. | PASS |
| FE-02 | Render upload button | Upload button displayed. | PASS |
| FE-03 | Check upload button without file | Button remains disabled. | PASS |
| FE-04 | Upload valid file | Original dataset displayed. | PASS |

### Frontend Test Results

- Total tests: 4
- Passed: 4
- Failed: 0

Command:

```bash
npm run test:run
```

### Production Build

Command:

```bash
npm run build
```

**Result:** Successful production build without TypeScript errors.

## 3. Manual Testing

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| MT-01 | Upload sample Parquet file | 20 records displayed. | PASS |
| MT-02 | Filter using quality score threshold 80 | 12 matching records displayed. | PASS |
| MT-03 | Rename `gene` to `gene_name` | Updated column name displayed. | PASS |
| MT-04 | Download transformed Parquet file | Downloaded file opens successfully in Pandas. | PASS |
| MT-05 | Upload a `.txt` file | Clear validation error displayed. | PASS |
| MT-06 | Filter with threshold 100 | Empty result displayed with 0 rows. | PASS |
| MT-07 | Rename a nonexistent column | Clear validation error displayed. | PASS |

### Manual Testing Evidence

Screenshots are stored in the `screenshots/` directory.

- `MT-05-invalid-file.png` – Invalid file upload validation.
- `MT-06-zero-row-filter.png` – Zero-row filter result.
- `MT-07-invalid-column.png` – Invalid column rename validation.

## 4. Final Summary

- Backend API implemented and tested successfully.
- Parquet upload, preview, transformation, and download functionality verified.
- React frontend integrated with FastAPI.
- Backend automated tests: 10 passed.
- Frontend automated tests: 4 passed.
- Backend overall code coverage: 78%.
- Frontend production build completed successfully.
- Manual tests: 7 passed.
- Screenshots captured for manual validation scenarios.

**Overall Result:** All executed automated and manual test cases passed.