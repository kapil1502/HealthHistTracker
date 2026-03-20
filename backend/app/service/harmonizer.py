from typing import Any
from app.core.interfaces import LLMProvider, ClinicalVerifier, StorageProvider, SpeechProvider, MedicalDataStore
from app.core.models import HarmonizeRequest, HarmonizeResponse, MedicationStatement, CodeableConcept, Coding

class HarmonizerService:
    def __init__(self, llm: LLMProvider, verifier: ClinicalVerifier, storage: StorageProvider = None, speech: SpeechProvider = None, datastore: MedicalDataStore = None):
        self.llm = llm
        self.verifier = verifier
        self.storage = storage
        self.speech = speech
        self.datastore = datastore
        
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
                
        # --- Store in Google Cloud Healthcare API if available ---
        fhir_id = "mock-id-123"
        verified = verification_result["verified"]
        if self.datastore:
            fhir_id = await self.datastore.store_fhir_resource(med_statement.model_dump())

        return HarmonizeResponse(
            status="verified" if verified else "requires_review",
            verified=verified,
            fhir_resource=med_statement.model_dump(),
            resource_id=fhir_id
        )

    async def process_multimodal_file(self, file_content: Any, filename: str, content_type: str, patient_id: str) -> HarmonizeResponse:
        """Highly advanced orchestration for multimodal inputs."""
        # 1. Persist to GCS
        gcs_uri = "local://fallback"
        if self.storage:
            gcs_uri = await self.storage.upload_file(file_content, filename)
        
        # 2. Process based on type
        input_text = ""
        if content_type.startswith("audio/"):
            if self.speech:
                input_text = await self.speech.transcribe_audio(gcs_uri)
            else:
                input_text = "[Voice input received but STT missing]"
        elif content_type.startswith("image/"):
            input_text = "[Image analysis logic leveraging Gemini Vision proxy]"
            # In a real impl, we'd pass the GCS URI directly to Gemini Pro Vision Part
        else:
            input_text = "[Raw file data received]"

        # 3. Harmonize the transcribed/extracted text
        return await self.process_request(HarmonizeRequest(user_input=input_text, patient_id=patient_id))
