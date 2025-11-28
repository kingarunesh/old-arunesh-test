def get_user_info(request):
    """Return user's real IP, operating system, and browser."""

    # -----------------------------
    # 1. Get Real IP Address
    # -----------------------------
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")

    # -----------------------------
    # 2. Get User-Agent String
    # -----------------------------
    ua = request.META.get("HTTP_USER_AGENT", "")

    # -----------------------------
    # 3. Detect OS
    # -----------------------------
    if "Windows" in ua:
        os = "Windows"
    elif "Mac" in ua:
        os = "MacOS"
    elif "Android" in ua:
        os = "Android"
    elif "iPhone" in ua or "iOS" in ua:
        os = "iOS"
    elif "Linux" in ua:
        os = "Linux"
    else:
        os = "Unknown"

    # -----------------------------
    # 4. Detect Browser
    # -----------------------------
    if "Chrome" in ua and "Edg" not in ua:
        browser = "Chrome"
    elif "Firefox" in ua:
        browser = "Firefox"
    elif "Safari" in ua and "Chrome" not in ua:
        browser = "Safari"
    elif "Edg" in ua:
        browser = "Edge"
    else:
        browser = "Unknown"

    return ip, os, browser