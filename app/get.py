from fastapi import APIRouter, HTTPException, Query

router = APIRouter()  # if not already defined

@router.get("/org/get")
def get_organization(organization_name: str = Query(..., description="Organization name to fetch")):
    org = master_db.find_one({"organization_name": organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org
