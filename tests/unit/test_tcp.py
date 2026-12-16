
import socket

from unittest.mock import MagicMock

from backend.app.diagnostics.tcp import check_tcp


def test_tcp_success(monkeypatch):
    mock_connection = MagicMock()

    monkeypatch.setattr(
        socket,
        "create_connection",
        lambda *args, **kwargs: mock_connection
    )

    result = check_tcp("google.com", 443)

    assert result["status"] == "success"
    assert result["host"] == "google.com"
    assert result["port"] == 443
    assert result["response_time_ms"] >= 0


def test_tcp_failure(monkeypatch):
    def mock_connection(*args, **kwargs):
        raise OSError("Connection refused")

    monkeypatch.setattr(
        socket,
        "create_connection",
        mock_connection
    )

    result = check_tcp("127.0.0.1", 9999)

    assert result["status"] == "failed"
    assert "Connection refused" in result["message"]


def test_tcp_empty_host():
    result = check_tcp("", 443)

    assert result["status"] == "error"
    assert result["message"] == "Host cannot be empty."


def test_tcp_invalid_port():
    result = check_tcp("google.com", 70000)

    assert result["status"] == "error"
    assert result["message"] == "Port must be between 1 and 65535."
