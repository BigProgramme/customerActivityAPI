from fastapi import FastAPI, Path
import json
import os
from typing import List, Dict, Any

# -------------------------------
# FastAPI setup with metadata
# -------------------------------
tags_metadata = [
    {
        "name": "Activities",
        "description": "Endpoints pour accéder aux activités des clients"
    },
    {
        "name": "Customers",
        "description": "Endpoints pour accéder aux activités par CustomerID"
    }
]

app = FastAPI(
    title="Customer Activity API",
    description="""
API permettant d'accéder aux activités simulées des clients (login, purchase, support, review) 
à partir du fichier `CustomerActivity.json`.  

Cette API est destinée à tester des pipelines, analyses en staging.
""",
    version="1.0.0",
    contact={
        "name": "Saint Heraud",
        "url": None,
        "email": None,
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    openapi_tags=tags_metadata
)

# -------------------------------
# Load JSON data
# -------------------------------
json_path = os.path.join(os.path.dirname(__file__), "CustomerActivity.json")
with open(json_path) as f:
    data: List[Dict[str, Any]] = json.load(f)

# -------------------------------
# Endpoints
# -------------------------------

@app.get("/customer-activity", summary="Toutes les activités", tags=["Activities"])
def get_customer_activity() -> List[Dict[str, Any]]:
    """
    Récupère la liste complète de toutes les activités clients.
    """
    return data


@app.get(
    "/customer-activity/{activity_id}",
    summary="Récupérer une activité par ID",
    tags=["Activities"]
)
def get_activity_by_id(
    activity_id: int = Path(..., description="ID unique de l'activité", ge=1)
) -> Dict[str, Any]:
    """
    Récupère une activité spécifique à partir de son ID.
    """
    for record in data:
        if record["ActivityID"] == activity_id:
            return record
    return {"error": "Activity not found"}


@app.get(
    "/customer-activity/customer/{customer_id}",
    summary="Récupérer toutes les activités d'un client",
    tags=["Customers"]
)
def get_activities_by_customer(
    customer_id: int = Path(..., description="ID du client", ge=1)
) -> List[Dict[str, Any]]:
    """
    Récupère toutes les activités d'un client donné.
    """
    results = [r for r in data if r["CustomerID"] == customer_id]
    if results:
        return results
    return {"error": "Customer not found"}
