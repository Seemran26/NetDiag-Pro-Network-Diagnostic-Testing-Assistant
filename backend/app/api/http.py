
from fastapi import APIRouter, Query

from backend.app.diagnostics.http import check_http

router = APIRouter(
    prefix="/api/diagnostics",
    tags=["Diagnostics"]
)


@router.get("/http")
def http_diagnostic(
    url: str = Query(..., min_length=1),
    timeout_seconds: float = Query(5.0, gt=0, le=30)
):
    return check_http(url, timeout_seconds)
