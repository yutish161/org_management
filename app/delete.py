@router.delete("/org/delete")
def delete_organization(organization_name: str = Query(..., description="Organization name to delete")):
    org = master_db.find_one({"organization_name": organization_name})
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    
    # Delete the organization's dynamic collection
    mongo_client.drop_collection(org["collection_name"])
    
    # Delete from master DB
    master_db.delete_one({"organization_name": organization_name})
    
    return {"message": "Organization deleted successfully"}
