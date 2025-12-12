from fastapi import APIRouter
from app.models.schemas import AdminLogin
from app.services.auth_service import verify_password, create_access_token
from app.database.mongo import master_db

router = APIRouter()

@router.post("/login")
def admin_login(payload: AdminLogin):
    admin_doc = master_db.organizations.find_one({"admin.email": payload.email})
    if not admin_doc:
        return {"error": "Admin not found"}

    hashed_pw = admin_doc["admin"]["password"]
    if not verify_password(payload.password, hashed_pw):
        return {"error": "Invalid password"}

    token = create_access_token({"admin_email": payload.email, "org_name": admin_doc["organization_name"]})
    return {"access_token": token}
