from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from app.core.models import HarmonizeRequest, HarmonizeResponse
from app.service.harmonizer import HarmonizerService
from app.infra.gemini import VertexGeminiProvider
from app.infra.clinical_db import MockRxNorm
from app.infra.storage import GCSStorageProvider
from app.infra.speech import GoogleSpeechProvider
from app.infra.healthcare import HealthcareAPIProvider

router = APIRouter()

def get_harmonizer_service():
    llm_provider = VertexGeminiProvider()
    clinical_verifier = MockRxNorm()
    storage = GCSStorageProvider()
    speech = GoogleSpeechProvider()
    datastore = HealthcareAPIProvider()
    return HarmonizerService(
        llm=llm_provider,
        verifier=clinical_verifier,
        storage=storage,
        speech=speech,
        datastore=datastore
    )

@router.post("/harmonize", response_model=HarmonizeResponse)
async def harmonize_medical_input(request: HarmonizeRequest, service: HarmonizerService = Depends(get_harmonizer_service)):
    try:
        response = await service.process_request(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@router.post("/process-file", response_model=HarmonizeResponse)
async def process_medical_file(
    file: UploadFile = File(...),
    patient_id: str = Form("patient-123"),
    service: HarmonizerService = Depends(get_harmonizer_service)
):
    try:
        content = await file.read()
        return await service.process_multimodal_file(
            file_content=content,
            filename=file.filename,
            content_type=file.content_type,
            patient_id=patient_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File processing failed: {str(e)}")
