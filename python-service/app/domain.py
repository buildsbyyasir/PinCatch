from typing import Any
from urllib.parse import urlparse
import re

ALLOWED_HOSTS = {"pinterest.com", "www.pinterest.com", "uk.pinterest.com", "ca.pinterest.com", "in.pinterest.com"}


def parse_pin_url(value: str) -> tuple[str, str]:
    parsed = urlparse(value.strip())
    if parsed.scheme != "https" or (parsed.hostname or "").lower() not in ALLOWED_HOSTS:
        raise ValueError("Use an HTTPS Pinterest Pin URL from an allowed Pinterest domain.")
    match = re.search(r"/pin/(\d+)(?:/|$)", parsed.path)
    if not match:
        raise ValueError("The URL must identify a Pinterest Pin, for example pinterest.com/pin/123456789/.")
    return match.group(1), parsed.hostname or "pinterest.com"


def run_tool(tool: str, data: dict[str, Any]) -> dict[str, Any]:
    if tool != "pin_url_check":
        raise ValueError("Unknown PinCatch tool.")
    if not (data.get("authorizedUse") is True or str(data.get("authorizedUse")).lower() in {"1", "true", "yes", "on"}):
        raise ValueError("Confirm that you own this Pin or have permission to save its media.")
    pin_id, host = parse_pin_url(str(data.get("pinUrl") or ""))
    return {"pinId": pin_id, "host": host, "valid": True, "nextStep": "Use the official Pinterest API with pins:read access for Pins available to the authenticated account."}


def run_analytics(action: str, data: dict[str, Any]) -> dict[str, Any]:
    if action != "collection-summary":
        raise ValueError("Unknown PinCatch analytics action.")
    pins = data.get("pins") or []
    if not isinstance(pins, list):
        raise ValueError("pins must be a list.")
    by_type: dict[str, int] = {}
    for item in pins:
        kind = str(item.get("mediaType") or "unknown").lower()
        by_type[kind] = by_type.get(kind, 0) + 1
    return {"pinCount": len(pins), "byMediaType": by_type}
