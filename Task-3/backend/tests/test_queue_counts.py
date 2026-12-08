
import sqlite3

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def test_client(tmp_path, monkeypatch):
    """Create a separate temporary database for each test."""

    test_db = tmp_path / "test_queue.db"

    with sqlite3.connect(test_db) as connection:
        connection.execute("""
            CREATE TABLE cases (
                case_id TEXT PRIMARY KEY,
                assay TEXT NOT NULL,
                review_status TEXT NOT NULL,
                blocked INTEGER NOT NULL,
                unlocked INTEGER NOT NULL
            )
        """)

    monkeypatch.setattr("main.DB_PATH", test_db)

    with TestClient(app) as client:
        yield client


def insert_case(
    test_db,
    case_id="C-TEST",
    assay="WGS",
    review_status="InReview",
    blocked=0,
    unlocked=0,
):
    """Insert one case into the temporary test database."""

    with sqlite3.connect(test_db) as connection:
        connection.execute(
            """
            INSERT INTO cases (
                case_id, assay, review_status, blocked, unlocked
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (case_id, assay, review_status, blocked, unlocked),
        )


def test_b1_empty_table_returns_zero_counts(test_client):
    response = test_client.get("/cases/queue-counts")

    assert response.status_code == 200
    assert response.json() == {
        "nbs": 0,
        "blueprint_wes": 0,
        "issue_qc": 0,
        "unlocked": 0,
    }


def test_b2_wgs_in_review_counts_in_nbs(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(test_db, assay="WGS", review_status="InReview")

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["nbs"] == 1
    assert data["blueprint_wes"] == 0
    assert data["issue_qc"] == 0
    assert data["unlocked"] == 0


def test_b3_wes_in_review_counts_in_blueprint(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(test_db, assay="WES", review_status="InReview")

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["nbs"] == 0
    assert data["blueprint_wes"] == 1
    assert data["issue_qc"] == 0
    assert data["unlocked"] == 0


def test_b4_wgs_processing_not_counted_in_nbs(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(test_db, assay="WGS", review_status="Processing")

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["nbs"] == 0


def test_b5_wgs_completed_not_counted_in_any_queue(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(test_db, assay="WGS", review_status="Completed")

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data == {
        "nbs": 0,
        "blueprint_wes": 0,
        "issue_qc": 0,
        "unlocked": 0,
    }


def test_b6_blocked_wgs_in_review_counts_only_in_issue_qc(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WGS",
        review_status="InReview",
        blocked=1,
    )

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["nbs"] == 0
    assert data["issue_qc"] == 1
    assert data["blueprint_wes"] == 0
    assert data["unlocked"] == 0


def test_b7_blocked_qcreview_counts_in_issue_qc(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WGS",
        review_status="QCReview",
        blocked=1,
    )

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["issue_qc"] == 1


def test_b8_blocked_completed_not_counted_in_issue_qc(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WGS",
        review_status="Completed",
        blocked=1,
    )

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["issue_qc"] == 0


def test_b9_unlocked_reportwriting_counts_only_in_unlocked(
    test_client, tmp_path
):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WGS",
        review_status="ReportWriting",
        blocked=0,
        unlocked=1,
    )

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["unlocked"] == 1
    assert data["nbs"] == 0


def test_b10_unlocked_cancelled_not_counted(test_client, tmp_path):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WES",
        review_status="Cancelled",
        blocked=0,
        unlocked=1,
    )

    response = test_client.get("/cases/queue-counts")

    assert response.json()["unlocked"] == 0


def test_b11_blocked_and_unlocked_case_counts_only_in_issue_qc(
    test_client, tmp_path
):
    test_db = tmp_path / "test_queue.db"

    insert_case(
        test_db,
        assay="WGS",
        review_status="InReview",
        blocked=1,
        unlocked=1,
    )

    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert data["issue_qc"] == 1
    assert data["unlocked"] == 0
    assert data["nbs"] == 0
    assert data["blueprint_wes"] == 0


def test_b12_full_seed_data_matches_expected_counts(test_client, tmp_path):
    from seed import SEED_CASES

    test_db = tmp_path / "test_queue.db"

    with sqlite3.connect(test_db) as connection:
        connection.executemany(
            """
            INSERT INTO cases (
                case_id, assay, review_status, blocked, unlocked
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            SEED_CASES,
        )

    response = test_client.get("/cases/queue-counts")

    assert response.json() == {
        "nbs": 7,
        "blueprint_wes": 7,
        "issue_qc": 9,
        "unlocked": 9,
    }


def test_b13_response_has_exactly_four_integer_fields(test_client):
    response = test_client.get("/cases/queue-counts")
    data = response.json()

    assert set(data.keys()) == {
        "nbs",
        "blueprint_wes",
        "issue_qc",
        "unlocked",
    }

    assert all(type(value) is int for value in data.values())

