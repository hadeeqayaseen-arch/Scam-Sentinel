import pytest
from src.utils.anonymiser import anonymise_text, contains_pii, extract_safe_indicators

def test_anonymise_phone():
    text = "Call me at 012-3456789"
    result = anonymise_text(text)
    assert "012-3456789" not in result
    assert "[PHONE_REDACTED]" in result

def test_anonymise_ic():
    text = "My IC is 900101-14-5566"
    result = anonymise_text(text)
    assert "900101-14-5566" not in result
    assert "[IC_REDACTED]" in result

def test_anonymise_email():
    text = "Email me at victim@example.com"
    result = anonymise_text(text)
    assert "victim@example.com" not in result
    assert "[EMAIL_REDACTED]" in result

def test_anonymise_account():
    text = "Transfer to 1234567890123456"
    result = anonymise_text(text)
    assert "1234567890123456" not in result
    assert "[ACCOUNT_REDACTED]" in result

def test_contains_pii():
    assert contains_pii("Hello 012-3456789") is True
    assert contains_pii("No PII here") is False

def test_extract_safe_indicators():
    text = "Click https://scam-site.com/login and call 019-8877665"
    indicators = extract_safe_indicators(text)
    assert "domain:scam-site.com" in indicators
    assert "phone_prefix:+6019" in indicators
    # Ensure raw PII is NOT in indicators
    for ind in indicators:
        assert "019-8877665" not in ind
