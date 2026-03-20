import os
from google.cloud import speech
from typing import BinaryIO

class GoogleSpeechProvider:
    def __init__(self):
        self.client = speech.SpeechClient()

    async def transcribe_audio(self, audio_uri: str) -> str:
        """Transcribes audio file from a GCS URI."""
        try:
            audio = speech.RecognitionAudio(uri=audio_uri)
            config = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=16000,
                language_code="en-US",
                model="medical_conversation" # Using medical specific model
            )

            response = self.client.recognize(config=config, audio=audio)
            
            transcript = " ".join([result.alternatives[0].transcript for result in response.results])
            return transcript
        except Exception as e:
            print(f"Speech-to-Text failed: {e}")
            return ""
