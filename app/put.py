from pydantic import BaseModel

class UpdateOrgSchema(BaseModel):
    organization_name: str
    email: str
    password: str

@router.put("/org/update")
def update_organization(payload: UpdateOrgSchema):
    org = master_db.find_one({"organization_name": payload.organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # Update admin email/password
    master_db.update_one(
        {"organization_name": payload.organization_name},
        {"$set": {"admin_user.email": payload.email,
                  "admin_user.hashed_password": hash_password(payload.password)}}
    )
    return {"message": "Organization updated successfully"}
