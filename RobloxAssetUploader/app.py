import os
import requests

API_KEY = "" # Use your own API key
FOLDER_PATH = "Decals" 

CREATOR_ID = 212183400  # your user ID or group ID
UPLOAD_URL = "https://apis.roblox.com/assets/v1/assets"

assetType = input("What type of assets are you uploading?: ")

headers = {
    "x-api-key": API_KEY
}

def upload_asset(file_path):
    file_name = os.path.basename(file_path)

    payload = {
        "assetType": "Decal",  
        "name": file_name,
        "displayName": file_name.replace(".png", ""),
        "description": "Uploaded via Python script",
        "creationContext": {
            "creator": {
                "userID" : CREATOR_ID
            }
        }
    }

    with open(file_path, "rb") as f:
        files = {
            "fileContent": (file_name, f)
        }

        response = requests.post(
            UPLOAD_URL,
            headers=headers,
            data={"request": str(payload).replace("'", '"')},
            files=files
        )

    if response.status_code == 200:
        print(f"Uploaded {file_name}")
    else:
        print(f"Failed {file_name}")
        print(response.text)

for file in os.listdir(FOLDER_PATH):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):
        upload_asset(os.path.join(FOLDER_PATH, file))