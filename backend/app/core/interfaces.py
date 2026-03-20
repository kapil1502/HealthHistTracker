from abc import ABC, abstractmethod
from typing import Any

class LLMProvider(ABC):
    @abstractmethod
    async def extract_entities(self, input_text: str, contextual_prompt: str) -> dict[str, Any]:
        """Extracts medical facts from unstructured text asynchronously."""
        pass

class ClinicalVerifier(ABC):
    @abstractmethod
    def verify_entity(self, entity_name: str, entity_type: str) -> dict[str, Any]:
        """Cross-references entity with RxNorm/SNOMED."""
        pass

class FHIRMapper(ABC):
    @abstractmethod
    def map_to_fhir(self, verified_data: dict[str, Any]) -> dict[str, Any]:
        """Maps standard dict to FHIR JSON."""
        pass
