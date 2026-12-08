# Task 3 – Test Report

## Expected Queue Counts (Hand Calculated)

**Seed dataset:** 38 made-up cases (C-001 to C-038).

| Queue | Expected Count |
|---|---:|
| NBS | 7 |
| Blueprint/WES | 7 |
| Issue/QC | 9 |
| Unlocked | 9 |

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


### Seed Data Verification

| Verification | Actual Result | Status |
|---|---|---|
| Total records inserted | 38 | PASS |
| Distinct review statuses | 11 | PASS |
| Assays covered | WGS and WES | PASS |
| Blocked/unlocked combinations | 4 | PASS |

### SQL Queue Count Verification

| Queue | Expected | Actual | Result |
|---|---:|---:|---|
| NBS | 7 | 7 | PASS |
| Blueprint/WES | 7 | 7 | PASS |
| Issue/QC | 9 | 9 | PASS |
| Unlocked | 9 | 9 | PASS |

**Verification method:** Single SQLite query using conditional aggregation with SUM(CASE WHEN ... THEN 1 ELSE 0 END).

**Overall result:** All four actual queue counts match the hand-calculated expected values.

**Backend automated tests:**
B1–B13: 13 passed, 0 failed.
Execution time: 0.76 seconds.
