from flask import Flask, request
from datetime import datetime, timezone
import re

app = Flask(__name__)

def parse_user_agent(ua):
    ua = ua or ""

    # ---- OS detection ----
    os_name = "Unknown"
    os_version = "Unknown"

    if "Android" in ua:
        os_name = "Android"
        match = re.search(r"Android ([0-9\.]+)", ua)
        if match:
            os_version = match.group(1)

    elif "iPhone" in ua or "iPad" in ua:
        os_name = "iOS"
        match = re.search(r"OS ([0-9_]+)", ua)
        if match:
            os_version = match.group(1).replace("_", ".")

    elif "Windows NT" in ua:
        os_name = "Windows"
        match = re.search(r"Windows NT ([0-9\.]+)", ua)
        if match:
            os_version = match.group(1)

    elif "Mac OS X" in ua:
        os_name = "macOS"
        match = re.search(r"Mac OS X ([0-9_]+)", ua)
        if match:
            os_version = match.group(1).replace("_", ".")

    elif "Linux" in ua:
        os_name = "Linux"

    # ---- Browser detection ----
    browser = "Unknown"

    if "Edg/" in ua:
        browser = "Microsoft Edge"
    elif "Chrome/" in ua and "Safari/" in ua:
        browser = "Chrome"
    elif "Firefox/" in ua:
        browser = "Firefox"
    elif "Safari/" in ua and "Chrome/" not in ua:
        browser = "Safari"

    # ---- Device class ----
    if "Mobile" in ua:
        device_class = "Mobile"
    elif "Tablet" in ua or "iPad" in ua:
        device_class = "Tablet"
    else:
        device_class = "Desktop"

    # ---- Manufacturer (best effort, Android only) ----
    manufacturer = "Unknown"

    android_models = {
        "SM-": "Samsung",
        "Pixel": "Google",
        "Redmi": "Xiaomi",
        "MI ": "Xiaomi",
        "OnePlus": "OnePlus",
        "Moto": "Motorola",
        "HUAWEI": "Huawei"
    }

    if os_name == "Android":
        for key, brand in android_models.items():
            if key in ua:
                manufacturer = brand
                break

    return os_name, os_version, browser, device_class, manufacturer


@app.route("/")
def track():
    ip_address = request.headers.get("X-Forwarded-For", request.remote_addr)
    user_agent = request.headers.get("User-Agent")

    os_name, os_version, browser, device_class, manufacturer = parse_user_agent(user_agent)

    timestamp = datetime.now(timezone.utc).isoformat()

    log_entry = f"""
Time: {timestamp}
IP Address: {ip_address}
OS: {os_name} {os_version}
Browser: {browser}
Device Type: {device_class}
Manufacturer: {manufacturer}
User-Agent: {user_agent}
----------------------------
"""

    print(log_entry)
    with open("click_logs.txt", "a") as f:
        f.write(log_entry)

    return f"""
    <h2>Link Clicked (Educational Test)</h2>
    <ul>
        <li><strong>IP Address:</strong> {ip_address}</li>
        <li><strong>OS:</strong> {os_name} {os_version}</li>
        <li><strong>Browser:</strong> {browser}</li>
        <li><strong>Device Type:</strong> {device_class}</li>
        <li><strong>Manufacturer:</strong> {manufacturer}</li>
    </ul>
    <p><small>This page logs standard request metadata for ethical security testing.</small></p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
