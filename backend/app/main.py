
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.dns import router as dns_router
from backend.app.api.tcp import router as tcp_router
from backend.app.api.http import router as http_router
from backend.app.api.combined import router as combined_router
from backend.app.api.history import router as history_router

from backend.app.database.history import initialize_database


app = FastAPI(
    title="NetDiag Pro API",
    description="Network Diagnostic and Testing Assistant",
    version="1.0.0"
)

# Initialize the SQLite database
initialize_database()

# Allow frontend connections from ports 5173 and 5174
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
app.include_router(dns_router)
app.include_router(tcp_router)
app.include_router(http_router)
app.include_router(combined_router)
app.include_router(history_router)


@app.get("/")
def home():
    return {
        "project": "NetDiag Pro",
        "status": "online",
        "message": "Network Diagnostic API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "NetDiag Pro Backend"
    }
