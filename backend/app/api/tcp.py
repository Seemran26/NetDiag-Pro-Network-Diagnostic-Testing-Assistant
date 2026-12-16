
from fastapi import APIRouter, Query

from backend.app.diagnostics.tcp import check_tcp

router = APIRouter(prefix="/api/diagnostics", tags=["Diagnostics"])


@router.get("/tcp")
def tcp_diagnostic(
    host: str = Query(..., min_length=1),
    port: int = Query(..., ge=1, le=65535)
):
    return check_tcp(host, port)
