
from urllib.parse import urlparse

from backend.app.diagnostics.dns import check_dns
from backend.app.diagnostics.tcp import check_tcp
from backend.app.diagnostics.http import check_http


def check_network(url: str) -> dict:
    url = url.strip()

    if not url:
        return {
            "status": "error",
            "message": "URL cannot be empty."
        }

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
        return {
            "status": "error",
            "message": "A valid HTTP or HTTPS URL is required."
        }

    domain = parsed_url.hostname
    port = parsed_url.port or (
        443 if parsed_url.scheme == "https" else 80
    )

    dns_result = check_dns(domain)

    tcp_result = check_tcp(domain, port)

    http_result = check_http(url)

    results = {
        "dns": dns_result,
        "tcp": tcp_result,
        "http": http_result
    }

    overall_status = (
        "success"
        if all(result["status"] == "success" for result in results.values())
        else "failed"
    )

    return {
        "status": overall_status,
        "url": url,
        "domain": domain,
        "port": port,
        "diagnostics": results
    }
