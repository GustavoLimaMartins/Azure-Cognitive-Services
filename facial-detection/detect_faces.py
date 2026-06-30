import requests
import json
from PIL import Image, ImageDraw
from dotenv import load_dotenv
import os
import sys
from io import BytesIO

# Load environment variables from .env file
load_dotenv()
# Get Azure Face API credentials from environment variables
AZURE_KEY = os.getenv('azure_key')
AZURE_ENDPOINT = os.getenv('azure_endpoint')
AZURE_REGION = os.getenv('azure_region')
# Check if credentials are available
if not AZURE_KEY or not AZURE_ENDPOINT or not AZURE_REGION:
    print("Error: Azure Face API credentials are not set in the .env file.")
    sys.exit(1)

# Function to detect faces in an image using Azure Face API
detect_faces_url = f"{AZURE_ENDPOINT}face/v1.0/detect"

headers = {
    'Ocp-Apim-Subscription-Key': AZURE_KEY,
    'Content-Type': 'application/json'
}

image_url = "https://fcb-abj-pre.s3.amazonaws.com/img/jugadors/763_ronaldinho.jpg"
body = {
    "url": image_url
}
response = requests.post(detect_faces_url, headers=headers, json=body)
print(json.dumps(response.json(), indent=2))

'''
params = {
    'detectionModel': 'detection_03',
    'recognitionModel': 'recognition_04',
    'returnFaceId': 'true',
    'returnFaceLandmarks': 'false',
    'returnFaceAttributes': 'glasses,occlusion,accessories,blur,exposure,noise'
}
response = requests.post(detect_faces_url, params=params, headers=headers, json=body)
print(json.dumps(response.json(), indent=2))
'''

response_image = requests.get(image_url)
image = Image.open(BytesIO(response_image.content))
draw = ImageDraw.Draw(image)
for face in response.json():
    rect = face['faceRectangle']
    left = rect['left']
    top = rect['top']
    width = rect['width']
    height = rect['height']
    draw.rectangle([(left, top), (left + width, top + height)], outline='red', width=2)

image.show()
# Convert to RGB mode if necessary (some formats use palette mode 'P')
if image.mode == 'P':
    image = image.convert('RGB')
image.save('detected_faces.jpg')
