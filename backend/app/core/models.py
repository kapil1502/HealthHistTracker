from pydantic import BaseModel
from typing import Optional, List, Any

# --- Client Request DTOs ---
class HarmonizeRequest(BaseModel):
    user_input: str
    patient_id: str

class HarmonizeResponse(BaseModel):
    status: str
    verified: bool
    fhir_resource: dict
    resource_id: Optional[str] = None

# --- Basic FHIR structures ---
class Coding(BaseModel):
    system: str
    code: str
    display: str

class CodeableConcept(BaseModel):
    coding: List[Coding]
    text: str

class MedicationStatement(BaseModel):
    resourceType: str = "MedicationStatement"
    status: str = "active"
    medicationCodeableConcept: CodeableConcept
    subject: dict[str, str]
    dosage: List[dict[str, Any]]
