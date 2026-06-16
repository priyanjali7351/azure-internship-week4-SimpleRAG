from azure.storage.blob import BlobServiceClient
import os
from dotenv import load_dotenv

load_dotenv()

blob_client = BlobServiceClient.from_connection_string(
    os.getenv("AZURE_STORAGE_CONNECTION_STRING")
)
container = os.getenv("AZURE_CONTAINER_NAME")

def upload_to_blob(file_bytes: bytes, filename: str) -> str:
    blob = blob_client.get_blob_client(container=container, blob=filename) #creates a blob client for a specific clob file in container
    blob.upload_blob(file_bytes, overwrite=True) #replace any exixting file with same name 
    return blob.url  # returns the blob URL