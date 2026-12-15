import urllib.request
import re
import json

uid = "e3f9cfe03c0e4aa79570cfd2402e65fd"
url = f"https://sketchfab.com/3d-models/logitech-mx-master-3s-{uid}"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8", errors="ignore")
    print("Page fetched. Size:", len(html))

    # Look for model data or script tags
    matches = re.findall(r'https?://[^\s"\'<>]+\.(?:bin|osgjs|gltf|glb|usdz)', html)
    print("Direct 3D URLs found:", len(matches))
    for m in matches[:5]:
        print(" ", m)

    # Check for config json embedded in html
    cfg_matches = re.findall(r'data-client-context="([^"]+)"', html)
    if cfg_matches:
        print("Found client context!")

except Exception as e:
    print("Error:", e)
