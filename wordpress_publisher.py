import os
import json
import base64
import html
import urllib.request
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET

RSS_FEEDS = {
    "BBC Bangla": "https://feeds.bbci.co.uk/bengali/rss.xml",
    "Google News Bangladesh": (
        "https://news.google.com/rss/search?"
        "q=Bangladesh&hl=bn&gl=BD&ceid=BD:bn"
    ),
}

WP_URL = os.environ["WP_URL"].rstrip("/")
WP_USERNAME = os.environ["WP_USERNAME"]
WP_APP_PASSWORD = os.environ["WP_APP_PASSWORD"].replace(" ", "")


def wp_request(url, data=None):

    
def wp_request(url, data=None):

    credentials = (
        f"{WP_USERNAME}:{WP_APP_PASSWORD}"
    ).encode("utf-8")

    token = base64.b64encode(credentials).decode("ascii")

    headers = {
        "Authorization": f"Basic {token}",
        "User-Agent": "Mozilla/5.0 DailyBanglaNews/1.0",
        "Accept": "application/json",
    }

    if data is not None:
        headers["Content-Type"] = "application/json"

    request = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method="POST" if data is not None else "GET",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:

            raw = response.read()
            content_type = response.headers.get("Content-Type", "")

            print("WordPress HTTP Status:", response.status)
            print("Response URL:", response.geturl())
            print("Content-Type:", content_type)

            if not raw.strip():
                raise RuntimeError("Empty WordPress response")

            if "json" not in content_type.lower():
                print("Unexpected response:")
                print(raw[:1000].decode("utf-8", errors="replace"))
                raise RuntimeError(
                    "WordPress returned HTML or non-JSON response"
                )

            try:
                return json.loads(raw.decode("utf-8-sig"))
            except json.JSONDecodeError as error:
                print("Invalid JSON:", error)
                print(raw[:1000].decode("utf-8", errors="replace"))
                raise

    except urllib.error.HTTPError as error:
        print("WordPress HTTP Error:", error.code)
        print(
            error.read(1000).decode(
                "utf-8", errors="replace"
            )
        )
        raise
