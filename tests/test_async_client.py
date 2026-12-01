import asyncio
import httpx
import pytest
from unittest.mock import AsyncMock, patch, MagicMock

from llm_client.async_client import AsyncOllamaClient
from llm_client.constants import DEFAULT_MODEL, DEFAULT_ENDPOINT


@pytest.fixture
def mock_response():
    resp = MagicMock()
    resp.status_code = 200
    resp.json.return_value = {"message": {"content": "Hello from LLM"}}
    resp.raise_for_status = MagicMock()
    return resp


@pytest.fixture
def mock_async_client(mock_response):
    """Mock httpx.AsyncClient so no real HTTP calls are made."""
    instance = AsyncMock()
    instance.post = AsyncMock(return_value=mock_response)
    instance.__aenter__ = AsyncMock(return_value=instance)
    instance.__aexit__ = AsyncMock(return_value=False)
    return instance


@pytest.mark.asyncio
async def test_chat_returns_content(mock_async_client):
    with patch("httpx.AsyncClient", return_value=mock_async_client):
        client = AsyncOllamaClient()
        result = await client.chat("You are helpful.", "Hi")
    assert result == "Hello from LLM"


@pytest.mark.asyncio
async def test_chat_sends_correct_body(mock_async_client):
    with patch("httpx.AsyncClient", return_value=mock_async_client):
        client = AsyncOllamaClient(model="test-model", endpoint="http://test:1234")
        await client.chat("sys prompt", "user prompt", temperature=0.3)

    call_args = mock_async_client.post.call_args
    assert call_args[0][0] == "http://test:1234"
    body = call_args[1]["json"]
    assert body["model"] == "test-model"
    assert body["messages"][0] == {"role": "system", "content": "sys prompt"}
    assert body["messages"][1] == {"role": "user", "content": "user prompt"}
    assert body["options"]["temperature"] == 0.3
    assert body["stream"] is False


@pytest.mark.asyncio
async def test_chat_raises_on_error():
    error_response = MagicMock()
    error_response.raise_for_status = MagicMock(
        side_effect=httpx.HTTPStatusError("500", request=MagicMock(), response=error_response)
    )

    instance = AsyncMock()
    instance.post = AsyncMock(return_value=error_response)
    instance.__aenter__ = AsyncMock(return_value=instance)
    instance.__aexit__ = AsyncMock(return_value=False)

    with patch("httpx.AsyncClient", return_value=instance):
        client = AsyncOllamaClient()
        with pytest.raises(httpx.HTTPStatusError):
            await client.chat("sys", "user")


@pytest.mark.asyncio
async def test_chat_concurrent_requests():
    """Verify gather works and all results come back."""
    mock_responses = [MagicMock() for _ in range(3)]
    for i, r in enumerate(mock_responses):
        r.json.return_value = {"message": {"content": f"response {i}"}}
        r.raise_for_status = MagicMock()

    call_count = 0

    async def fake_post(*args, **kwargs):
        nonlocal call_count
        call_count += 1
        return mock_responses[call_count - 1]

    instance = AsyncMock()
    instance.post = fake_post
    instance.__aenter__ = AsyncMock(return_value=instance)
    instance.__aexit__ = AsyncMock(return_value=False)

    with patch("httpx.AsyncClient", return_value=instance):
        client = AsyncOllamaClient()
        results = await asyncio.gather(
            client.chat("sys", "p1"),
            client.chat("sys", "p2"),
            client.chat("sys", "p3"),
        )

    assert results == ["response 0", "response 1", "response 2"]
    assert call_count == 3   