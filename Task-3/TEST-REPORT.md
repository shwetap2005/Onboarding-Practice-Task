# Task 3 – Test Report

## 1. Test Summary

| Item                     | Result                             |
| ------------------------ | ---------------------------------- |
| Task                     | Queue Counts API and React Sidebar |
| Date                     | 09 December 2026                   |
| Seed dataset             | 38 cases                           |
| Backend automated tests  | 13 passed, 0 failed                |
| Frontend automated tests | 6 passed, 0 failed                 |
| Total automated tests    | 19 passed, 0 failed                |
| Manual tests             | 11 passed, 0 failed                |
| Coverage                 | Not measured                       |

## 2. Expected Queue Counts (Hand Calculated)

**Seed dataset:** 38 made-up cases (C-001 to C-038).

| Queue         | Expected Count |
| ------------- | -------------: |
| NBS           |              7 |
| Blueprint/WES |              7 |
| Issue/QC      |              9 |
| Unlocked      |              9 |

### Seed Data Coverage

- Total cases: 38
- Assays covered: WGS and WES
- Review statuses covered: All 11
- Blocked/unlocked combinations covered: All 4
- Edge cases: Completed and Cancelled statuses
- Cases not matching any queue: 6

### Expected API Response

```json
{
  "nbs": 7,
  "blueprint_wes": 7,
  "issue_qc": 9,
  "unlocked": 9
}
```

### Assumptions

- SQLite stores Boolean values as 0 (False) and 1 (True).
- All seed records use made-up case data.
- Each queue count is calculated independently using the specified conditions.

## 3. Seed Data Verification

| Verification                  | Actual Result | Status |
| ----------------------------- | ------------- | ------ |
| Total records inserted        | 38            | PASS   |
| Distinct review statuses      | 11            | PASS   |
| Assays covered                | WGS and WES   | PASS   |
| Blocked/unlocked combinations | 4             | PASS   |

## 4. SQL Queue Count Verification

| Queue         | Expected | Actual | Result |
| ------------- | -------: | -----: | ------ |
| NBS           |        7 |      7 | PASS   |
| Blueprint/WES |        7 |      7 | PASS   |
| Issue/QC      |        9 |      9 | PASS   |
| Unlocked      |        9 |      9 | PASS   |

**Verification method:** Single SQLite query using conditional aggregation with `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`.

**Overall result:** All four actual queue counts match the hand-calculated expected values.

## 5. Automated Test Results

### Backend – Pytest

| ID     | Test Case                 | Result |
| ------ | ------------------------- | ------ |
| B1–B13 | Backend queue count tests | PASS   |

**Result:** 13 passed, 0 failed.

### Frontend – Vitest and React Testing Library

| ID | Test Case                            | Result |
| -- | ------------------------------------ | ------ |
| F1 | Successful response                  | PASS   |
| F2 | Zero count display                   | PASS   |
| F3 | API call failure                     | PASS   |
| F4 | Loading state                        | PASS   |
| F5 | Page load calls service exactly once | PASS   |
| F6 | Refresh button calls service again   | PASS   |

**Result:** 6 passed, 0 failed.

**Overall automated test result:** 19 passed, 0 failed.

## 6. Manual Test Results

| ID  | Steps Performed                                                                  | Expected Result                                                 | Actual Result                                            | Status | Screenshot                              |
| --- | -------------------------------------------------------------------------------- | --------------------------------------------------------------- | -------------------------------------------------------- | ------ | --------------------------------------- |
| M1  | Opened queue counts API endpoint                                                 | Four expected queue counts returned                             | All four counts matched expected values                  | PASS   | `screenshots/M1-api-response.png`       |
| M2  | Opened Swagger documentation and tested endpoint                                 | Endpoint listed and returns correct JSON                        | Endpoint listed and returned expected JSON               | PASS   | `screenshots/M2-swagger.png`            |
| M3  | Opened React dashboard                                                           | Four sidebar items with correct badges                          | All four items and initial counts displayed correctly    | PASS   | `screenshots/M3-dashboard-load.png`     |
| M4  | Checked DevTools Network after page load                                         | Exactly one queue-counts API call                               | One API call verified                                    | PASS   | `screenshots/M4-network-one-call.png`   |
| M5  | Set blocked=1 on WGS InReview case C-002 and clicked Refresh                     | NBS decreases by 1 and Issue/QC increases by 1                  | NBS: 7 to 6; Issue/QC: 9 to 10                           | PASS   | `screenshots/M5-blocked-case.png`       |
| M6  | Set unlocked=1 on WES InReview case C-009 and clicked Refresh                    | Blueprint/WES decreases by 1 and Unlocked increases by 1        | Blueprint/WES: 7 to 6; Unlocked: 9 to 10                 | PASS   | `screenshots/M6-unlocked-case.png`      |
| M7  | Restored C-002 to blocked=0, changed its status to Completed and clicked Refresh | NBS decreases by 1 and other counts remain unchanged            | NBS: 7 to 6; other counts remained 6, 9 and 10           | PASS   | `screenshots/M7-completed-case.png`     |
| M8  | Deleted all case records and clicked Refresh                                     | All badges display 0, not —                                     | All four badges displayed 0                              | PASS   | `screenshots/M8-empty-database.png`     |
| M9  | Stopped backend and clicked Refresh                                              | All badges display —, error message appears, app does not crash | All badges displayed — and error message appeared        | PASS   | `screenshots/M9-backend-error.png`      |
| M10 | Restarted backend and clicked Refresh                                            | Correct counts return and error disappears                      | Counts returned to 6, 6, 9, 10 and error disappeared     | PASS   | `screenshots/M10-backend-recovery.png`  |
| M11 | Tested dashboard at 375px mobile width                                           | Sidebar remains readable without content being cut off          | All queue names and badges remained visible and readable | PASS   | `screenshots/M11-mobile-responsive.png` |

**Manual testing result:** 11 passed, 0 failed.

### Database Modification Method

A small Python script using the `sqlite3` module was used to modify database records for manual tests M5–M8.

A database backup was created before M8. After the empty-database test, the backup was restored successfully, and all 38 records were verified.

## 7. Bugs Found and Fixed

| Bug                                       | How Found                  | Cause                                                                   | Fix                                                           |
| ----------------------------------------- | -------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------- |
| Dashboard headings were difficult to read | Frontend visual inspection | Default Vite CSS styles affected the page appearance                    | Updated `index.css` with clean dashboard styling              |
| Duplicate API calls during development    | M4 Network inspection      | React StrictMode caused an additional development-mode effect execution | Removed StrictMode wrapper and verified the page-load request |

## 8. Assumptions Made

- SQLite Boolean values are stored as 0 and 1.
- Seed records contain made-up case data.
- The backend and frontend run on separate development servers.
- The frontend communicates with the backend through the queue counts API.
- All four queue counts are returned as integers, including zero.
- Queue counts are calculated independently according to the specified conditions.
- Python scripts were used for database modifications during manual testing.
- The database backup was restored after M8 to support the remaining tests.

## 9. Open Questions for the Demo

- Demonstrate how the backend calculates all four counts using one SQL aggregation query.
- Explain how the React frontend fetches and refreshes queue counts.
- Demonstrate error handling when the backend is unavailable.
- Explain the automated and manual testing approach.

## 10. Final Submission Checklist

- [x] Backend implementation completed.
- [x] Frontend implementation completed.
- [x] Backend automated tests passed.
- [x] Frontend automated tests passed.
- [x] All 11 manual tests completed.
- [x] All 11 manual test screenshots saved.
- [x] README.md prepared with setup, run, test commands and assumptions.
- [x] TEST-REPORT.md completed.
- [x] Final Git review and commit.
- [x] Push final changes to GitHub.

**Overall status:** All 19 automated tests and all 11 manual tests passed.
