
from unittest.mock import MagicMock

from backend.app.diagnostics.http import check_http


def test_http_success(monkeypatch):
    mock_response = MagicMock()
    mock_response.status = 200
    mock_response.__enter__.return_value = mock_response

    monkeypatch.setattr(
        "backend.app.diagnostics.http.urlopen",
        lambda *args, **kwargs: mock_response
    )

    result = check_http("https://google.com")

    assert result["status"] == "success"
    assert result["status_code"] == 200
    assert result["response_time_ms"] >= 0


def test_http_not_found(monkeypatch):
    from urllib.error import HTTPError

    def mock_urlopen(*args, **kwargs):
        raise HTTPError(
            "https://example.com/missing",
            404,
            "Not Found",
            None,
            None
        )

    monkeypatch.setattr(
        "backend.app.diagnostics.http.urlopen",
        mock_urlopen
    )

    result = check_http("https://example.com/missing")

    assert result["status"] == "failed"
    assert result["status_code"] == 404


def test_http_invalid_url():
    result = check_http("not-a-valid-url")

    assert result["status"] == "error"
    assert result["message"] == "A valid HTTP or HTTPS URL is required."


def test_http_empty_url():
    result = check_http("")

    assert result["status"] == "error"
    assert result["message"] == "URL cannot be empty."
