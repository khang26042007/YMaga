from __future__ import annotations

import os
import tempfile
import urllib.request
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from moderation_service import moderate_comment

app = FastAPI(title="AI Moderation Service", version="v1")


class ModerationRequest(BaseModel):
    comment_id: Optional[str] = Field(default=None)
    text: Optional[str] = Field(default=None)
    image_url: Optional[str] = Field(default=None)


def _download_image_to_tempfile(image_url: str) -> str:
    try:
        suffix = Path(image_url).suffix.lower()
        if suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
            suffix = ".jpg"

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            with urllib.request.urlopen(image_url, timeout=15) as response:
                tmp.write(response.read())
            return tmp.name
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to download image_url: {e}")


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "ai-moderation",
        "version": "v1",
    }


@app.post("/moderate")
def moderate(req: ModerationRequest) -> dict:
    temp_path = None

    try:
        if (req.text is None or not str(req.text).strip()) and (
            req.image_url is None or not str(req.image_url).strip()
        ):
            raise HTTPException(
                status_code=400,
                detail="Both text and image_url are empty.",
            )

        image_path = None

        if req.image_url and str(req.image_url).strip():
            temp_path = _download_image_to_tempfile(req.image_url)
            image_path = temp_path

        return moderate_comment(
            text=req.text,
            image_path=image_path,
            comment_id=req.comment_id,
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("moderation_api:app", host="0.0.0.0", port=8000, reload=False)
#http://127.0.0.1:8000/docs