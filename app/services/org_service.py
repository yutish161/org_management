from app.database.mongo import master_db
from app.services.auth_service import hash_password

def create_organization(org_name, email, password):
    # Check if org exists
    if master_db.organizations.find_one({"organization_name": org_name}):
        return {"error": "Organization already exists"}
    
    # Create dynamic collection for org
    org_collection_name = f"org_{org_name}"
    master_db.client[org_collection_name]  # just accessing creates it

    # Create admin
    hashed_pw = hash_password(password)
    admin_doc = {"email": email, "password": hashed_pw, "org": org_name}

    # Save in master DB
    master_db.organizations.insert_one({
        "organization_name": org_name,
        "collection_name": org_collection_name,
        "admin": admin_doc
    })

    return {"organization_name": org_name, "collection_name": org_collection_name}
