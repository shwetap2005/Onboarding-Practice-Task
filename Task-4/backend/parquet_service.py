
import pandas as pd


def filter_by_quality(df: pd.DataFrame, threshold: float) -> pd.DataFrame:
    """Return rows whose quality_score meets the threshold."""

    if "quality_score" not in df.columns:
        raise ValueError("Column 'quality_score' does not exist")

    return df[df["quality_score"] >= threshold].copy()


def rename_column(
    df: pd.DataFrame,
    old_name: str,
    new_name: str
) -> pd.DataFrame:
    """Rename an existing column."""

    if old_name not in df.columns:
        raise ValueError(f"Column '{old_name}' does not exist")

    if not new_name.strip():
        raise ValueError("New column name cannot be empty")

    if new_name in df.columns and new_name != old_name:
        raise ValueError(f"Column '{new_name}' already exists")

    return df.rename(columns={old_name: new_name}).copy()
