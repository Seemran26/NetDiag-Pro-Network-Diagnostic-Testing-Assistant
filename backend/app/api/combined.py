
from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse

from backend.app.diagnostics.combined import check_network
from backend.app.database.history import save_diagnostic
from backend.app.reports.html_report import generate_html_report

router = APIRouter(
    prefix="/api/diagnostics",
    tags=["Diagnostics"]
)


@router.get("/combined")
def combined_diagnostic(url: str = Query(..., min_length=1)):
    result = check_network(url)
    save_diagnostic(result)
    return result


@router.get("/report")
def download_report(url: str = Query(..., min_length=1)):
    result = check_network(url)
    html_report = generate_html_report(result)

    return HTMLResponse(
        content=html_report,
        headers={
            "Content-Disposition": "attachment; filename=netdiag_report.html"
        }
    )
