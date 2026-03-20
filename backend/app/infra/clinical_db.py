from app.core.interfaces import ClinicalVerifier
from typing import Any

class MockRxNorm(ClinicalVerifier):
    def verify_entity(self, entity_name: str, entity_type: str) -> dict[str, Any]:
        """Provides a deterministic mock of a clinical verification DB."""
        term = entity_name.lower()
        if "metoprolol" in term or "heart pill" in term:
            return {
                "verified": True,
                "code": "866814",
                "system": "http://www.nlm.nih.gov/research/umls/rxnorm",
                "display": "Metoprolol Tartrate 50 MG Oral Tablet"
            }
        
        return {
            "verified": False,
            "code": "UNKNOWN",
            "system": "http://www.nlm.nih.gov/research/umls/rxnorm",
            "display": entity_name
        }
