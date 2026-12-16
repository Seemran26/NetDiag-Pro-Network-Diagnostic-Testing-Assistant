
from fastapi import APIRouter

from backend.app.database.history import get_history

router = APIRouter(
    prefix="/api/diagnostics",
    tags=["Diagnostic History"]
)


@router.get("/history")
def diagnostic_history():
    return {
        "total_records": len(get_history()),
        "history": get_history()
    }
