
import backend.app.diagnostics.combined as combined


def mock_successful_checks(monkeypatch):
    monkeypatch.setattr(
        combined,
        "check_dns",
        lambda domain: {"status": "success"}
    )

    monkeypatch.setattr(
        combined,
        "check_tcp",
        lambda host, port: {"status": "success"}
    )

    monkeypatch.setattr(
        combined,
        "check_http",
        lambda url: {"status": "success"}
    )


def test_combined_success(monkeypatch):
    mock_successful_checks(monkeypatch)

    result = combined.check_network("https://google.com")

    assert result["status"] == "success"
    assert result["domain"] == "google.com"
    assert result["port"] == 443


def test_combined_failure(monkeypatch):
    mock_successful_checks(monkeypatch)

    monkeypatch.setattr(
        combined,
        "check_tcp",
        lambda host, port: {"status": "failed"}
    )

    result = combined.check_network("https://google.com")

    assert result["status"] == "failed"


def test_combined_invalid_url():
    result = combined.check_network("invalid-url")

    assert result["status"] == "error"


def test_combined_empty_url():
    result = combined.check_network("")

    assert result["status"] == "error"
