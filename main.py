import httpx
import uvicorn
from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# Try to import the local html.py file. 
# Since 'html' is a standard library module, we need to be careful.
# If running from this directory, 'import html' should pick up the local file 
# because sys.path[0] is the current directory.
try:
    from html import html_content
except ImportError:
    # Fallback or handle the case where stdlib html is imported instead
    # This can happen if the environment is set up differently.
    # We will assume for now that 'html.py' in the local dir is accessible.
    import sys
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from html import html_content


app = FastAPI()

SPLITWISE_API_URL = "https://secure.splitwise.com/api/v3.0"

class ApiKeyRequest(BaseModel):
    apiKey: str

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return html_content

@app.post("/api/download")
async def download_data(request: ApiKeyRequest):
    api_key = request.apiKey
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    async with httpx.AsyncClient() as client:
        # Splitwise API calls
        # Note: The original code uses fetch which defaults to GET
        
        friend_response = await client.get(
            f"{SPLITWISE_API_URL}/get_friends", 
            headers=headers
        )
        
        if friend_response.status_code != 200:
            return Response(
                content='{"error": "Error in getting friends"}', 
                status_code=friend_response.status_code, 
                media_type="application/json"
            )

        group_response = await client.get(
            f"{SPLITWISE_API_URL}/get_groups", 
            headers=headers
        )

        if group_response.status_code != 200:
            return Response(
                content='{"error": "Error in getting groups"}', 
                status_code=group_response.status_code, 
                media_type="application/json"
            )

        return {
            "friends": friend_response.json().get("friends"),
            "groups": group_response.json().get("groups"),
        }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)