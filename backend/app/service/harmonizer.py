from typing import Any
from app.core.interfaces import LLMProvider, ClinicalVerifier
from app.core.models import HarmonizeRequest, HarmonizeResponse, MedicationStatement, CodeableConcept, Coding

class HarmonizerService:
    def __init__(self, llm: LLMProvider, verifier: ClinicalVerifier):
        self.llm = llm
        self.verifier = verifier
        
    async def process_request(self, request: HarmonizeRequest) -> HarmonizeResponse:
        system_prompt = "You are a medical data extraction assistant."
        
        extracted = await self.llm.extract_entities(request.user_input, system_prompt)
        med_name = extracted.get("medication", "Unknown")
        freq = extracted.get("frequency", "Unknown")
        
        verification_result = self.verifier.verify_entity(med_name, "medication")
        
        coding = Coding(
            system=verification_result.get("system", "unknown"),
            code=verification_result.get("code", "unknown"),
            display=verification_result.get("display", med_name)
        )
        
        concept = CodeableConcept(
            coding=[coding],
            text=request.user_input
        )
        
        med_statement = MedicationStatement(
            medicationCodeableConcept=concept,
            subject={"reference": f"Patient/{request.patient_id}"},
            dosage=[
                {
                    "text": freq,
                    "timing": {
                        "repeat": {
                            "frequency": 1,
                            "period": 1,
                            "periodUnit": "d"
                        }
                    }
                }
            ]
        )
        
        return HarmonizeResponse(
            status="success" if verification_result["verified"] else "requires_review",
            verified=verification_result["verified"],
            fhir_resource=med_statement.model_dump()
        )
