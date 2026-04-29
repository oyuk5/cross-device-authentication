from fastapi import Request


def extract_ip(request: Request) -> str:
    """
    Extract the real client IP with a priority chain:
      1. X-Forwarded-For (first entry, set by proxies/load balancers)
      2. X-Real-IP       (set by nginx)
      3. request.client.host (direct connection fallback)

    SECURITY NOTE:
      - X-Forwarded-For can be spoofed by clients if your proxy does not
        strip or overwrite it. Treat this as "best effort" data, not
        a trusted security control.
      - For stricter setups, only trust headers set by YOUR own proxy
        and configure nginx/CloudFlare to always overwrite them.

    PRIVACY NOTE (GDPR / CCPA):
      - IP addresses are PII in most jurisdictions.
      - If you only need country-level analytics, consider storing only
        the anonymized form (see anonymize_ip() below) instead of the raw IP.
      - Ensure your privacy policy discloses IP collection and retention period.
    """
    # 1. X-Forwarded-For: may contain a chain like "client, proxy1, proxy2"
    x_forwarded_for = request.headers.get("X-Forwarded-For")
    if x_forwarded_for:
        # Take the first (leftmost) IP — the original client
        ip = x_forwarded_for.split(",")[0].strip()
        if ip:
            return ip

    # 2. X-Real-IP: set by nginx as a single IP
    x_real_ip = request.headers.get("X-Real-IP")
    if x_real_ip:
        return x_real_ip.strip()

    # 3. Direct connection fallback
    if request.client:
        return request.client.host

    return "unknown"


def anonymize_ip(ip: str) -> str:
    """
    Optional: Mask the last octet (IPv4) or last 80 bits (IPv6)
    for GDPR-friendly storage.
    """
    if ":" in ip:
        # IPv6 — zero out last 80 bits (keep first 3 groups)
        parts = ip.split(":")
        return ":".join(parts[:3]) + "::"
    elif "." in ip:
        # IPv4 — mask last octet
        parts = ip.split(".")
        return ".".join(parts[:3]) + ".0"
    return ip