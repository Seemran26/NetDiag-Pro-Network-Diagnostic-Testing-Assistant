
import time
import ssl
import certifi

from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def check_http(url: str, timeout: int = 10):
    """
    Check HTTP/HTTPS connectivity and response status.
    Uses certifi certificates for secure HTTPS verification.
    """

    start_time = time.perf_counter()

    try:
        # Check whether URL is empty
        if not url or not url.strip():
            return {
                "status": "error",
                "url": url,
                "status_code": None,
                "response_time_ms": 0,
                "message": "URL cannot be empty."
            }

        # Parse and validate URL
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            return {
                "status": "error",
                "url": url,
                "status_code": None,
                "response_time_ms": 0,
                "message": "A valid HTTP or HTTPS URL is required."
            }

        # Create secure SSL context using certifi
        ssl_context = ssl.create_default_context(
            cafile=certifi.where()
        )

        # Create HTTP request
        request = Request(
            url,
            headers={"User-Agent": "NetDiag-Pro/1.0"}
        )

        # Send HTTP or HTTPS request
        if parsed_url.scheme == "https":
            response = urlopen(
                request,
                timeout=timeout,
                context=ssl_context
            )
        else:
            response = urlopen(
                request,
                timeout=timeout
            )

        with response:
            status_code = response.status

        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "success",
            "url": url,
            "status_code": status_code,
            "response_time_ms": response_time,
            "message": "HTTP/HTTPS request successful."
        }

    except HTTPError as error:
        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "failed",
            "url": url,
            "status_code": error.code,
            "response_time_ms": response_time,
            "message": f"HTTP error: {error.code} - {error.reason}"
        }

    except URLError as error:
        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "failed",
            "url": url,
            "status_code": None,
            "response_time_ms": response_time,
            "message": f"Connection error: {error.reason}"
        }

    except Exception as error:
        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "status": "failed",
            "url": url,
            "status_code": None,
            "response_time_ms": response_time,
            "message": f"Unexpected error: {str(error)}"
        }
