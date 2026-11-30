from __future__ import annotations
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from app.domain import run_tool, run_analytics

APP_NAME = "PinCatch Python Service"
app = FastAPI(title=APP_NAME, version="1.0.0", description='Pinterest Pin URL validation and official API media inspection for Pins accessible to an authorized account.')

class ExecuteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: str = Field(min_length=1, max_length=80)
    input: dict[str, Any] = Field(default_factory=dict)

class AnalyticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    data: dict[str, Any] = Field(default_factory=dict)

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"service": APP_NAME, "tool": "pin_url_check", "analytics": "project-specific"}

@app.post("/api/v1/tools/execute")
def execute_tool(request: ExecuteRequest):
    try:
        return {"tool": request.tool, "result": run_tool(request.tool, request.input)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/analytics/{action}")
def analytics(action: str, request: AnalyticsRequest):
    try:
        return {"action": action, "result": run_analytics(action, request.data)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


class PinInspectRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    pinUrl: str = Field(min_length=12, max_length=2048)
    authorizedUse: bool = True

@app.post("/api/v1/pinterest/pins/inspect")
async def inspect_pinterest_pin(request: PinInspectRequest):
    import os
    import httpx
    from app.domain import parse_pin_url
    if not request.authorizedUse:
        raise HTTPException(status_code=400, detail="Confirm that you own this Pin or have permission to save it.")
    token = os.getenv("PINTEREST_ACCESS_TOKEN", "").strip()
    if not token:
        raise HTTPException(status_code=503, detail="Configure PINTEREST_ACCESS_TOKEN with the official pins:read scope.")
    try:
        pin_id, _ = parse_pin_url(request.pinUrl)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    try:
        async with httpx.AsyncClient(timeout=12.0) as client:
            response = await client.get(f"https://api.pinterest.com/v5/pins/{pin_id}", headers={"Authorization": f"Bearer {token}", "Accept": "application/json"})
        if response.status_code in (401, 403, 404):
            raise HTTPException(status_code=response.status_code, detail="Pinterest did not authorize access to this Pin. Check account ownership, shared-board access, and pins:read scope.")
        if response.status_code == 429:
            raise HTTPException(status_code=429, detail="Pinterest API rate limit reached. Try again later.")
        response.raise_for_status()
        payload = response.json()
    except HTTPException:
        raise
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Pinterest API request failed.") from exc
    media = payload.get("media") or {}
    images = media.get("images") or {}
    assets = [{"variant": key, "width": value.get("width"), "height": value.get("height"), "url": value.get("url")} for key, value in images.items() if isinstance(value, dict) and value.get("url")]
    return {"pinId": pin_id, "title": payload.get("title"), "description": payload.get("description"), "mediaType": media.get("media_type"), "assets": assets, "isOwner": payload.get("is_owner"), "source": "Pinterest API v5", "note": "Only assets returned for Pins accessible to this authenticated account are shown. Save or reuse media only when you own it or have permission."}
