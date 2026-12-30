import os

from dotenv import load_dotenv
from google.api_core.client_options import ClientOptions
from google.cloud import documentai

# Read your IDs from the .env file
load_dotenv()

project_id = os.environ["DOCUMENT_AI_PROJECT_ID"]
location = os.environ["DOCUMENT_AI_LOCATION"]
processor_id = os.environ["DOCUMENT_AI_PROCESSOR_ID"]

# Connect to Document AI and name the processor to use
def read_text(image, mime_type):
    """Sends a photo to Document AI and returns the text it read."""
    client = documentai.DocumentProcessorServiceClient(
        client_options=ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")
    )
    name = client.processor_path(project_id, location, processor_id)
    request = documentai.ProcessRequest(
        name=name,
        raw_document=documentai.RawDocument(content=image, mime_type=mime_type),
    )
    result = client.process_document(request=request)
    return result.document.text


if __name__ == "__main__":
    with open("receipt.png", "rb") as f:
        image = f.read()
    text = read_text(image, "image/png")
    print(text)
    with open("receipt.txt", "w") as f:
        f.write(text)