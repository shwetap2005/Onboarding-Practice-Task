
import pandas as pd
import pytest

from parquet_service import filter_by_quality, rename_column


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "gene": ["BRCA1", "TP53", "EGFR"],
        "quality_score": [95, 60, 85]
    })


def test_filter_by_quality(sample_df):
    result = filter_by_quality(sample_df, 80)

    assert len(result) == 2
    assert all(result["quality_score"] >= 80)


def test_filter_zero_rows(sample_df):
    result = filter_by_quality(sample_df, 100)

    assert len(result) == 0


def test_rename_column(sample_df):
    result = rename_column(sample_df, "gene", "gene_name")

    assert "gene_name" in result.columns
    assert "gene" not in result.columns


def test_rename_missing_column(sample_df):
    with pytest.raises(ValueError):
        rename_column(sample_df, "missing", "new_name")
