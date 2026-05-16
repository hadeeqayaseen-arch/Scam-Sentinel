import pytest
import httpx
import respx
from src.utils.url_resolver import resolve_url

@pytest.mark.asyncio
async def test_resolve_url_no_redirect(respx_mock):
    # Mocking the HTTP request
    respx_mock.get("https://example.com").mock(
        return_value=httpx.Response(200, text="<html><title>Test Page</title><body>Hello World</body></html>")
    )
    
    result = await resolve_url("example.com")
    assert result.final_url == "https://example.com"
    assert result.redirect_count == 0
    assert result.page_title == "Test Page"

@pytest.mark.asyncio
async def test_resolve_url_with_redirects(respx_mock):
    # Mocking redirect chain: bit.ly -> middle.com -> final.com
    respx_mock.get("https://bit.ly/scam").mock(
        return_value=httpx.Response(301, headers={"Location": "https://middle.com"})
    )
    respx_mock.get("https://middle.com").mock(
        return_value=httpx.Response(302, headers={"Location": "https://final.com"})
    )
    respx_mock.get("https://final.com").mock(
        return_value=httpx.Response(200, text="<html><title>Final</title></html>")
    )
    
    result = await resolve_url("https://bit.ly/scam")
    assert result.final_url == "https://final.com"
    assert result.redirect_count == 2
    assert result.redirect_chain == [
        "https://bit.ly/scam",
        "https://middle.com",
        "https://final.com"
    ]
    assert result.page_title == "Final"

@pytest.mark.asyncio
async def test_resolve_url_unreachable(respx_mock):
    respx_mock.get("https://broken.com").mock(side_effect=httpx.ConnectError("Failed"))
    
    result = await resolve_url("https://broken.com")
    assert result.is_reachable is False
    assert "Failed" in result.error
