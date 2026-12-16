
from fastapi import APIRouter, Query

from backend.app.diagnostics.dns import check_dns

router = APIRouter(prefix="/api/diagnostics", tags=["Diagnostics"])


@router.get("/dns")
def dns_diagnostic(domain: str = Query(..., min_length=1)):
    return check_dns(domain)
