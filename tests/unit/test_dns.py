
import socket

from backend.app.diagnostics.dns import check_dns


def test_dns_success(monkeypatch):
    def mock_getaddrinfo(*args, **kwargs):
        return [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("142.250.134.100", 0)),
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("142.250.134.101", 0)),
        ]

    monkeypatch.setattr(socket, "getaddrinfo", mock_getaddrinfo)

    result = check_dns("google.com")

    assert result["status"] == "success"
    assert len(result["ip_addresses"]) == 2
    assert result["response_time_ms"] >= 0


def test_dns_failure(monkeypatch):
    def mock_getaddrinfo(*args, **kwargs):
        raise socket.gaierror("DNS lookup failed")

    monkeypatch.setattr(socket, "getaddrinfo", mock_getaddrinfo)

    result = check_dns("invalid.example")

    assert result["status"] == "failed"
    assert result["ip_addresses"] == []


def test_dns_empty_domain():
    result = check_dns("")

    assert result["status"] == "error"
    assert result["message"] == "Domain name cannot be empty."
