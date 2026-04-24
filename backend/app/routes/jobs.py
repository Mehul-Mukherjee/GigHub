from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.db.session import SessionLocal
from app.models.job import Job
from app.models.user import User
from app.services.matcher import calculate_distance

router = APIRouter()


# -----------------------------
# DB Dependency
# -----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -----------------------------
# Pydantic Schema
# -----------------------------
class JobCreate(BaseModel):
    title: str
    description: str
    pay: int
    latitude: float
    longitude: float


# -----------------------------
# Create Job
# -----------------------------
@router.post("/")
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    new_job = Job(**job.model_dump())

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {
        "id": new_job.id,
        "title": new_job.title,
        "description": new_job.description,
        "pay": new_job.pay,
        "latitude": new_job.latitude,
        "longitude": new_job.longitude
    }


# -----------------------------
# Get All Jobs
# -----------------------------
@router.get("/")
def get_jobs(db: Session = Depends(get_db)):
    jobs = db.query(Job).all()

    return [
        {
            "id": j.id,
            "title": j.title,
            "description": j.description,
            "pay": j.pay,
            "latitude": j.latitude,
            "longitude": j.longitude
        }
        for j in jobs
    ]


# -----------------------------
# GEO MATCHING (CORE USP)
# -----------------------------
@router.get("/{job_id}/matches")
def get_matches(job_id: int, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    workers = db.query(User).filter(User.role == "worker").all()

    matches = []

    for worker in workers:
        if worker.latitude is None or worker.longitude is None:
            continue

        distance = calculate_distance(
            job.latitude,
            job.longitude,
            worker.latitude,
            worker.longitude
        )

        if distance <= 10:  # 10 km radius (MVP constraint)
            matches.append({
                "worker_id": worker.id,
                "name": worker.name,
                "distance_km": round(distance, 2)
            })

    matches.sort(key=lambda x: x["distance_km"])

    return {
        "job_id": job_id,
        "total_matches": len(matches),
        "matches": matches
    }