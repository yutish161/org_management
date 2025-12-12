from fastapi import APIRouter
from app.models.schemas import OrgCreate
from app.services import org_service

router = APIRouter()

@router.post("/create")
def create_org(payload: OrgCreate):
    return org_service.create_organization(payload.organization_name, payload.email, payload.password)
