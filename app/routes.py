from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from app.utils import hash_password, verify_password, mongo_client

router = APIRouter()

# ----- Schemas -----
class OrgCreateSchema(BaseModel):
    organization_name: str
    email: str
    password: str

class UpdateOrgSchema(BaseModel):
    organization_name: str
    email: str
    password: str

class AdminLoginSchema(BaseModel):
    email: str
    password: str

# ----- MongoDB Master DB -----
master_db = mongo_client["master"]["organizations"]

# ----- Endpoints -----
@router.post("/org/create")
def create_organization(payload: OrgCreateSchema):
    if master_db.find_one({"organization_name": payload.organization_name}):
        raise HTTPException(status_code=400, detail="Organization already exists")

    collection_name = f"org_{payload.organization_name}"
    mongo_client["org_db"][collection_name]  # creates empty collection

    admin_user = {
        "email": payload.email,
        "hashed_password": hash_password(payload.password)
    }

    master_db.insert_one({
        "organization_name": payload.organization_name,
        "collection_name": collection_name,
        "admin_user": admin_user
    })

    return {"message": "Organization created", "organization_name": payload.organization_name, "collection_name": collection_name}

@router.get("/org/get")
def get_organization(organization_name: str = Query(...)):
    org = master_db.find_one({"organization_name": organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org

@router.put("/org/update")
def update_organization(payload: UpdateOrgSchema):
    org = master_db.find_one({"organization_name": payload.organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    master_db.update_one(
        {"organization_name": payload.organization_name},
        {"$set": {"admin_user.email": payload.email,
                  "admin_user.hashed_password": hash_password(payload.password)}}
    )
    return {"message": "Organization updated successfully"}

@router.delete("/org/delete")
def delete_organization(organization_name: str = Query(...)):
    org = master_db.find_one({"organization_name": organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    mongo_client["org_db"].drop_collection(org["collection_name"])
    master_db.delete_one({"organization_name": organization_name})
    return {"message": "Organization deleted successfully"}

@router.post("/admin/login")
def admin_login(payload: AdminLoginSchema):
    org = master_db.find_one({"admin_user.email": payload.email})
    if not org or not verify_password(payload.password, org["admin_user"]["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"token": f"fake-jwt-for-{payload.email}", "organization": org["organization_name"]}
