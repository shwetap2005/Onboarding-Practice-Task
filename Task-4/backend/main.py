from typing import Annotated
from io import BytesIO

import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile, Form 
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from parquet_service import filter_by_quality, rename_column


app = FastAPI(title="Parquet Rule Tester API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RuleRequest(BaseModel):
    rule_type: str
    threshold: float | None = None
    old_name: str | None = None
    new_name: str | None = None


def read_parquet_file(file: UploadFile) -> pd.DataFrame:
    if not file.filename or not file.filename.lower().endswith(".parquet"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid .parquet file"
        )

    try:
        content = file.file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        return pd.read_parquet(BytesIO(content), engine="pyarrow")

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted Parquet file"
        )


@app.post("/upload")
def upload_parquet(file: UploadFile = File(...)):
    df = read_parquet_file(file)

    return {
        "columns": list(df.columns),
        "total_rows": len(df),
        "data": df.to_dict(orient="records")
    }


@app.post("/apply-rule")
def apply_rule(
    rule: Annotated[RuleRequest, Form()],
    file: UploadFile = File(...)
):
    df = read_parquet_file(file)

    try:
        if rule.rule_type == "filter":
            if rule.threshold is None:
                raise HTTPException(
                    status_code=400,
                    detail="Threshold is required for filtering"
                )

            result = filter_by_quality(df, rule.threshold)

        elif rule.rule_type == "rename":
            if not rule.old_name or rule.new_name is None:
                raise HTTPException(
                    status_code=400,
                    detail="Old and new column names are required"
                )

            result = rename_column(df, rule.old_name, rule.new_name)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported rule type"
            )

        return {
            "columns": list(result.columns),
            "total_rows": len(result),
            "data": result.to_dict(orient="records")
        }

    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/download")
def download_parquet(
    rule: Annotated[RuleRequest, Form()],
    file: UploadFile = File(...)
):
    df = read_parquet_file(file)

    try:
        if rule.rule_type == "filter":
            if rule.threshold is None:
                raise HTTPException(
                    status_code=400,
                    detail="Threshold is required for filtering"
                )

            result = filter_by_quality(df, rule.threshold)

        elif rule.rule_type == "rename":
            if not rule.old_name or rule.new_name is None:
                raise HTTPException(
                    status_code=400,
                    detail="Old and new column names are required"
                )

            result = rename_column(df, rule.old_name, rule.new_name)

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported rule type"
            )

    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    buffer = BytesIO()
    result.to_parquet(buffer, engine="pyarrow", index=False)
    buffer.seek(0)

    return StreamingResponse(
        buffer,
        media_type="application/vnd.apache.parquet",
        headers={
            "Content-Disposition": 'attachment; filename="transformed.parquet"'
        }
    )
