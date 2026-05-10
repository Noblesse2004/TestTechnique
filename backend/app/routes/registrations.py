from fastapi import APIRouter, HTTPException
from app.services import registration_service

router = APIRouter()


@router.delete("/registrations/{registration_id}", status_code=200)
def cancel_registration(registration_id: str):
    deleted = registration_service.delete_registration(registration_id)
    if not deleted:
        raise HTTPException(
            status_code=404,
            detail={"error": "NOT_FOUND", "message": "Cette inscription n'existe pas."},
        )
    return {"message": "Inscription annulee avec succes."}
