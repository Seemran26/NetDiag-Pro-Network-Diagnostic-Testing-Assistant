
import socket
import time


def check_tcp(host: str, port: int, timeout_seconds: float = 5.0) -> dict:
    host = host.strip()

    if not host:
        return {
            "status": "error",
            "host": host,
            "port": port,
            "message": "Host cannot be empty."
        }

    if not 1 <= port <= 65535:
        return {
            "status": "error",
            "host": host,
            "port": port,
            "message": "Port must be between 1 and 65535."
        }

    start_time = time.perf_counter()

    try:
        with socket.create_connection(
            (host, port),
            timeout=timeout_seconds
        ):
            response_time = round(
                (time.perf_counter() - start_time) * 1000, 2
            )

            return {
                "status": "success",
                "host": host,
                "port": port,
                "response_time_ms": response_time,
                "message": "TCP connection successful."
            }

    except (OSError, ValueError) as error:
        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "failed",
            "host": host,
            "port": port,
            "response_time_ms": response_time,
            "message": f"TCP connection failed: {error}"
        }
