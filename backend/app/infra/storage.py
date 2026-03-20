import os
from google.cloud import storage
from typing import BinaryIO

class GCSStorageProvider:
    def __init__(self):
        self.bucket_name = os.getenv("GCS_BUCKET_NAME", "medical-history-harmonizer-assets")
        self.client = storage.Client()
        
    async def upload_file(self, file_content: BinaryIO, filename: str) -> str:
        """Uploads a file to GCS and returns the path."""
        try:
            bucket = self.client.bucket(self.bucket_name)
            blob = bucket.blob(filename)
            blob.upload_from_file(file_content)
            return f"gs://{self.bucket_name}/{filename}"
        except Exception as e:
            # Fallback for local development or if bucket doesn't exist
            print(f"GCS Upload failed: {e}")
            return f"local://{filename}"
