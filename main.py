from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import string
import secrets

app = FastAPI(title="Tiny URL Shortener API")

# In-memory storage
url_db = {}

class URLRequest(BaseModel):
    url: str

def generate_short_id(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(secrets.choice(chars) for _ in range(length))


@app.post("/shorten")
def shorten_url(request: URLRequest):
    short_id = generate_short_id()

    # Ensure no collision
    while short_id in url_db:
        short_id = generate_short_id()

    url_db[short_id] = request.url

    return {
        "short_id": short_id,
        "short_url": f"http://127.0.0.1:8000/r/{short_id}"
    }


@app.get("/r/{short_id}")
def redirect_to_url(short_id: str):
    if short_id not in url_db:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url_db[short_id])