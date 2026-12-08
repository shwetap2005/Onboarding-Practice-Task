from database import create_table, get_connection

SEED_CASES = [
    # Normal WGS cases
    ("C-001", "WGS", "preQC", 0, 0),
    ("C-002", "WGS", "InReview", 0, 0),
    ("C-003", "WGS", "InCuration", 0, 0),
    ("C-004", "WGS", "PreReporting", 0, 0),
    ("C-005", "WGS", "2ndOpinion", 0, 0),
    ("C-006", "WGS", "ReportWriting", 0, 0),
    ("C-007", "WGS", "ReadyforLD", 0, 0),

    # Normal WES cases
    ("C-008", "WES", "preQC", 0, 0),
    ("C-009", "WES", "InReview", 0, 0),
    ("C-010", "WES", "InCuration", 0, 0),
    ("C-011", "WES", "PreReporting", 0, 0),
    ("C-012", "WES", "2ndOpinion", 0, 0),
    ("C-013", "WES", "ReportWriting", 0, 0),
    ("C-014", "WES", "ReadyforLD", 0, 0),

    # Blocked cases
    ("C-015", "WGS", "preQC", 1, 0),
    ("C-016", "WES", "Processing", 1, 0),
    ("C-017", "WGS", "QCReview", 1, 0),
    ("C-018", "WES", "InReview", 1, 0),
    ("C-019", "WGS", "InCuration", 1, 0),
    ("C-020", "WES", "PreReporting", 1, 1),
    ("C-021", "WGS", "2ndOpinion", 1, 1),
    ("C-022", "WES", "ReportWriting", 1, 1),
    ("C-023", "WGS", "ReadyforLD", 1, 1),

    # Unlocked cases
    ("C-024", "WGS", "preQC", 0, 1),
    ("C-025", "WES", "Processing", 0, 1),
    ("C-026", "WGS", "QCReview", 0, 1),
    ("C-027", "WES", "InReview", 0, 1),
    ("C-028", "WGS", "InCuration", 0, 1),
    ("C-029", "WES", "PreReporting", 0, 1),
    ("C-030", "WGS", "2ndOpinion", 0, 1),
    ("C-031", "WES", "ReportWriting", 0, 1),
    ("C-032", "WGS", "ReadyforLD", 0, 1),

    # Edge cases
    ("C-033", "WGS", "Completed", 0, 0),
    ("C-034", "WES", "Cancelled", 0, 0),
    ("C-035", "WGS", "Completed", 1, 0),
    ("C-036", "WES", "Cancelled", 1, 1),
    ("C-037", "WES", "Completed", 0, 1),
    ("C-038", "WGS", "Cancelled", 0, 1),
]

def seed_database():
    # Ensure the cases table exists
    create_table()

    with get_connection() as connection:
        # Remove previously inserted records
        connection.execute("DELETE FROM cases")

        # Insert all seed records
        connection.executemany(
            """
            INSERT INTO cases (
                case_id,
                assay,
                review_status,
                blocked,
                unlocked
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            SEED_CASES
        )

        print(f"Successfully inserted {len(SEED_CASES)} cases.")


if __name__ == "__main__":
    seed_database()
