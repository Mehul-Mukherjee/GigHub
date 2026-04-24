from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import auth, jobs, users, payments

app = FastAPI(
    title="GigHub API",
    version="1.0",
    description="Hyperlocal Gig Marketplace Backend"
)

# -----------------------------
# CORS (Flutter / Web Support)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later in production (your domain/app)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Routes Registration
# -----------------------------
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(payments.router, prefix="/payments", tags=["Payments"])


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
def root():
    return {
        "message": "GigHub API Running 🚀",
        "status": "healthy"
    }


# -----------------------------
# Health Check Endpoint
# -----------------------------
@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "GigHub backend"
    }