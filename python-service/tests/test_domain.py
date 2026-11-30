import pytest
from app.domain import run_tool, run_analytics


def test_pincatch_validates_authorized_pin_url():
    result = run_tool("pin_url_check", {"pinUrl": "https://www.pinterest.com/pin/123456789012345678/", "authorizedUse": True})
    assert result["pinId"] == "123456789012345678"
    assert result["valid"] is True


def test_pincatch_rejects_unapproved_content():
    with pytest.raises(ValueError):
        run_tool("pin_url_check", {"pinUrl": "https://www.pinterest.com/pin/123456789012345678/", "authorizedUse": False})


def test_unknown_tool_is_rejected():
    with pytest.raises(ValueError):
        run_tool("unknown-tool", {})


def test_collection_summary():
    result = run_analytics("collection-summary", {"pins": [{"mediaType": "image"}, {"mediaType": "video"}, {"mediaType": "image"}]})
    assert result["pinCount"] == 3
    assert result["byMediaType"]["image"] == 2


def test_pincatch_rejects_external_host():
    with pytest.raises(ValueError):
        run_tool("pin_url_check", {"pinUrl": "https://not-pinterest.example/pin/12345/", "authorizedUse": True})


def test_pinterest_api_requires_server_token(monkeypatch):
    from fastapi.testclient import TestClient
    from app.main import app
    monkeypatch.delenv("PINTEREST_ACCESS_TOKEN", raising=False)
    response = TestClient(app).post("/api/v1/pinterest/pins/inspect", json={"pinUrl": "https://www.pinterest.com/pin/123456789012345678/", "authorizedUse": True})
    assert response.status_code == 503
