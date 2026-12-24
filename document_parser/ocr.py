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
client = documentai.DocumentProcessorServiceClient(
    client_options=ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")
)
name = client.processor_path(project_id, location, processor_id)

# Read the photo as bytes
with open("receipt.png", "rb") as f:
    image = f.read()

# Send it, and get the text back
request = documentai.ProcessRequest(
    name=name,
    raw_document=documentai.RawDocument(content=image, mime_type="image/png"),
)
result = client.process_document(request=request)
text = result.document.text
print(text)

# Save the text, so the next steps don't need Google
with open("receipt.txt", "w") as f:
    f.write(text)