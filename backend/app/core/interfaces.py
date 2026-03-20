from abc import ABC, abstractmethod
from typing import Any
from typing import Any

class LLMProvider(ABC):
    @abstractmethod
    async def extract_entities(self, input_text: str, contextual_prompt: str) -> dict[str, Any]:
        """Extracts medical facts from unstructured text asynchronously."""
        pass

class ClinicalVerifier(ABC):
    @abstractmethod
    def verify_entity(self, entity_name: str, entity_type: str) -> dict[str, Any]:
        """Verifies clinical terms against standardized databases (RxNorm/SNOMED)."""
        pass

class StorageProvider(ABC):
    @abstractmethod
    async def upload_file(self, file_content: Any, filename: str) -> str:
        """Uploads a file and returns its URI."""
        ...

class SpeechProvider(ABC):
    @abstractmethod
    async def transcribe_audio(self, audio_uri: str) -> str:
        """Transcribes audio from a URI."""
        ...

class MedicalDataStore(ABC):
    @abstractmethod
    async def store_fhir_resource(self, resource: dict[str, Any]) -> str:
        """Stores a FHIR resource and returns its ID/Name."""
        ...

class FHIRMapper(ABC):
    @abstractmethod
    def map_to_fhir(self, verified_data: dict[str, Any]) -> dict[str, Any]:
        """Maps standard dict to FHIR JSON."""
        pass
