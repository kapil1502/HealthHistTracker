import os
import json
from googleapiclient import discovery
from typing import Any

class HealthcareAPIProvider:
    def __init__(self):
        self.project_id = os.getenv("GCP_PROJECT_ID")
        self.location = os.getenv("GCP_LOCATION", "us-central1")
        self.dataset_id = os.getenv("HEALTHCARE_DATASET_ID")
        self.fhir_store_id = os.getenv("FHIR_STORE_ID")
        self.service = discovery.build('healthcare', 'v1')

    async def store_fhir_resource(self, resource: dict[str, Any]) -> str:
        """Stores a FHIR resource in the Cloud Healthcare FHIR store."""
        if not all([self.project_id, self.dataset_id, self.fhir_store_id]):
            print("Healthcare API config missing, skipping storage.")
            return "mock-id-123"

        try:
            fhir_store_name = f'projects/{self.project_id}/locations/{self.location}/datasets/{self.dataset_id}/fhirStores/{self.fhir_store_id}'
            resource_type = resource.get("resourceType")
            
            # Using the discovery based client
            request = self.service.projects().locations().datasets().fhirStores().fhir().create(
                parent=fhir_store_name,
                type=resource_type,
                body=resource
            )
            response = request.execute()
            return response.get("name", "created")
        except Exception as e:
            print(f"Healthcare API storage failed: {e}")
            return "error-id"
