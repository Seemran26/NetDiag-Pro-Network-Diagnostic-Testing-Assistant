
import socket
import time


def check_dns(domain: str) -> dict:
    domain = domain.strip()

    if not domain:
        return {
            "status": "error",
            "domain": domain,
            "message": "Domain name cannot be empty."
        }

    start_time = time.perf_counter()

    try:
        results = socket.getaddrinfo(
            domain,
            None,
            family=socket.AF_UNSPEC,
            type=socket.SOCK_STREAM
        )

        ip_addresses = sorted({
            result[4][0] for result in results
        })

        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "success",
            "domain": domain,
            "ip_addresses": ip_addresses,
            "response_time_ms": response_time,
            "message": "DNS resolution successful."
        }

    except socket.gaierror as error:
        return {
            "status": "failed",
            "domain": domain,
            "ip_addresses": [],
            "response_time_ms": round(
                (time.perf_counter() - start_time) * 1000, 2
            ),
            "message": f"DNS resolution failed: {error}"
        }
