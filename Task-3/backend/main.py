
import sqlite3

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import DB_PATH


app = FastAPI(title="Queue Counts API")

# Allow requests from the React development server.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueueCounts(BaseModel):
    nbs: int
    blueprint_wes: int
    issue_qc: int
    unlocked: int


@app.get("/cases/queue-counts", response_model=QueueCounts)
def get_queue_counts():
    """Return counts for all four queues using one SQL query."""

    query = """
        SELECT
            COALESCE(SUM(
                CASE WHEN
                    assay = 'WGS'
                    AND blocked = 0
                    AND unlocked = 0
                    AND review_status IN (
                        'preQC', 'InReview', 'InCuration',
                        'PreReporting', '2ndOpinion',
                        'ReportWriting', 'ReadyforLD'
                    )
                THEN 1 ELSE 0 END
            ), 0) AS nbs,

            COALESCE(SUM(
                CASE WHEN
                    assay = 'WES'
                    AND blocked = 0
                    AND unlocked = 0
                    AND review_status IN (
                        'preQC', 'InReview', 'InCuration',
                        'PreReporting', '2ndOpinion',
                        'ReportWriting', 'ReadyforLD'
                    )
                THEN 1 ELSE 0 END
            ), 0) AS blueprint_wes,

            COALESCE(SUM(
                CASE WHEN
                    blocked = 1
                    AND review_status IN (
                        'preQC', 'Processing', 'QCReview',
                        'InReview', 'InCuration', 'PreReporting',
                        '2ndOpinion', 'ReportWriting', 'ReadyforLD'
                    )
                THEN 1 ELSE 0 END
            ), 0) AS issue_qc,

            COALESCE(SUM(
                CASE WHEN
                    blocked = 0
                    AND unlocked = 1
                    AND review_status NOT IN ('Completed', 'Cancelled')
                THEN 1 ELSE 0 END
            ), 0) AS unlocked

        FROM cases;
    """

    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row
        result = connection.execute(query).fetchone()

    return dict(result)
