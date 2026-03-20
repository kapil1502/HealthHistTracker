import pytest
from httpx import AsyncClient
from httpx import ASGITransport
from app.api.endpoints import router
from main import app

@pytest.mark.asyncio
async def test_harmonize_endpoint_success():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/api/v1/harmonize", json={
            "user_input": "I take that red heart pill every morning",
            "patient_id": "patient-123"
        })
    assert response.status_code == 200
    data = response.json()
    assert data["verified"] is True
    assert data["fhir_resource"]["resourceType"] == "MedicationStatement"
    assert "Metoprolol" in data["fhir_resource"]["medicationCodeableConcept"]["coding"][0]["display"]

@pytest.mark.asyncio
async def test_harmonize_endpoint_unverified():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/api/v1/harmonize", json={
            "user_input": "I am taking snake oil",
            "patient_id": "patient-999"
        })
    assert response.status_code == 200
    data = response.json()
    assert data["verified"] is False
    assert data["status"] == "requires_review"

@pytest.mark.asyncio
async def test_harmonize_endpoint_invalid_payload():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/api/v1/harmonize", json={
            "wrong_field": "data"
        })
    assert response.status_code == 422 # FastAPI standard validation error
