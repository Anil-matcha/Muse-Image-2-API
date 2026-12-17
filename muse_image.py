"""Minimal Python client for the Muse Image 2 API on Muapi.

    from muse_image import MuseImage
    client = MuseImage()  # reads MUAPI_API_KEY
    url = client.text_to_image("A cozy reading nook by a rain-streaked window", aspect_ratio="16:9", resolution="2K")
"""
import os
import time
import requests

BASE = "https://api.muapi.ai/api/v1"
RATIOS = ("1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9")
RESOLUTIONS = ("1K", "2K")


class MuseImage:
    def __init__(self, api_key=None, poll_interval=3, timeout=600):
        self.key = api_key or os.environ["MUAPI_API_KEY"]
        self.headers = {"x-api-key": self.key, "Content-Type": "application/json"}
        self.poll_interval = poll_interval
        self.timeout = timeout

    def _submit(self, endpoint, body):
        body = {k: v for k, v in body.items() if v not in (None, "", [])}
        r = requests.post(f"{BASE}/{endpoint}", headers=self.headers, json=body, timeout=60)
        r.raise_for_status()
        return r.json()["request_id"]

    def wait(self, request_id):
        deadline = time.time() + self.timeout
        while time.time() < deadline:
            res = requests.get(f"{BASE}/predictions/{request_id}/result", headers=self.headers, timeout=60).json()
            if res.get("status") == "completed":
                return res["outputs"][0]
            if res.get("status") == "failed":
                raise RuntimeError(f"generation failed: {res}")
            time.sleep(self.poll_interval)
        raise TimeoutError(request_id)

    def text_to_image(self, prompt, aspect_ratio="1:1", resolution="1K", wait=True):
        rid = self._submit("muse-image-2-text-to-image", {"prompt": prompt, "aspect_ratio": aspect_ratio, "resolution": resolution})
        return self.wait(rid) if wait else rid

    def edit(self, prompt, images, aspect_ratio=None, resolution="1K", wait=True):
        rid = self._submit("muse-image-2-edit", {"prompt": prompt, "images_list": list(images), "aspect_ratio": aspect_ratio, "resolution": resolution})
        return self.wait(rid) if wait else rid
