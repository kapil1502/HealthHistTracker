from fastapi import APIRouter, Depends, HTTPException
from app.core.models import HarmonizeRequest, HarmonizeResponse
from app.service.harmonizer import HarmonizerService
from app.infra.gemini import GeminiProvider
from app.infra.clinical_db import MockRxNorm

router = APIRouter()

def get_harmonizer_service() -> HarmonizerService:
    llm_provider = GeminiProvider()
    clinical_verifier = MockRxNorm()
    return HarmonizerService(llm=llm_provider, verifier=clinical_verifier)

@router.post("/harmonize", response_model=HarmonizeResponse)
async def harmonize_medical_input(request: HarmonizeRequest, service: HarmonizerService = Depends(get_harmonizer_service)):
    try:
        response = await service.process_request(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
