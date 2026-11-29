import json, os, urllib.request
def models():
    base = os.environ.get("GATEWAY_BASE_URL", "")
    key = os.environ.get("GATEWAY_API_KEY", "")
    req = urllib.request.Request(base + "/models", headers={"Authorization": "Bearer " + key})
    return [m["id"] for m in json.load(urllib.request.urlopen(req, timeout=30))["data"]]
