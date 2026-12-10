
from io import BytesIO

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


@pytest.fixture
def parquet_bytes():
    """Create sample Parquet data for API tests."""
    df = pd.DataFrame({
        "variant_id": ["VAR001", "VAR002", "VAR003"],
        "gene": ["BRCA1", "TP53", "EGFR"],
        "quality_score": [95, 60, 85]
    })

    buffer = BytesIO()
    df.to_parquet(buffer, engine="pyarrow", index=False)
    return buffer.getvalue()


def test_upload_valid_parquet(parquet_bytes):
    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.parquet",
                parquet_bytes,
                "application/octet-stream"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["total_rows"] == 3


def test_upload_empty_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "empty.parquet",
                b"",
                "application/octet-stream"
            )
        }
    )

    assert response.status_code == 400
    assert "empty" in response.json()["detail"].lower()


def test_upload_non_parquet_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "data.txt",
                b"This is not a Parquet file",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
    assert "parquet" in response.json()["detail"].lower()


def test_filter_zero_rows(parquet_bytes):
    response = client.post(
        "/apply-rule",
        data={
            "rule_type": "filter",
            "threshold": "100"
        },
        files={
            "file": (
                "sample.parquet",
                parquet_bytes,
                "application/octet-stream"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["total_rows"] == 0
    assert response.json()["data"] == []


def test_rename_nonexistent_column(parquet_bytes):
    response = client.post(
        "/apply-rule",
        data={
            "rule_type": "rename",
            "old_name": "missing_column",
            "new_name": "new_column"
        },
        files={
            "file": (
                "sample.parquet",
                parquet_bytes,
                "application/octet-stream"
            )
        }
    )

    assert response.status_code == 400
    assert "does not exist" in response.json()["detail"]


def test_download_valid_parquet(parquet_bytes):
    response = client.post(
        "/download",
        data={
            "rule_type": "rename",
            "old_name": "gene",
            "new_name": "gene_name"
        },
        files={
            "file": (
                "sample.parquet",
                parquet_bytes,
                "application/octet-stream"
            )
        }
    )

    assert response.status_code == 200

    downloaded_df = pd.read_parquet(
        BytesIO(response.content)
    )

    assert len(downloaded_df) == 3
    assert "gene_name" in downloaded_df.columns
    assert "gene" not in downloaded_df.columns
