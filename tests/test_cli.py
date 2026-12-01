import pytest
from unittest.mock import patch, MagicMock, AsyncMock

from llm_client import cli
from llm_client.constants import DEFAULT_MODEL


@pytest.fixture
def mock_client_cls():
    with patch("llm_client.cli.OllamaClient") as m:
        m.return_value.chat.return_value = "response"
        yield m


@pytest.fixture
def mock_async_client_cls():
    with patch("llm_client.cli.AsyncOllamaClient") as m:
        m.return_value.chat = AsyncMock(return_value="async response")
        yield m


class TestArgumentParsing:
    def test_defaults(self, mock_client_cls):
        with patch("sys.argv", ["cli", "hello"]):
            cli.main()

        mock_client_cls.assert_called_once_with(model=DEFAULT_MODEL)
        mock_client_cls.return_value.chat.assert_any_call(
            system_prompt=cli.DEFAULT_SYSTEM_PROMPT,
            user_prompt="hello",
            temperature=cli.DEFAULT_TEMPERATURE,
        )

    def test_custom_temperature(self, mock_client_cls):
        with patch("sys.argv", ["cli", "-t", "0.1", "hi"]):
            cli.main()

        mock_client_cls.return_value.chat.assert_any_call(
            system_prompt=cli.DEFAULT_SYSTEM_PROMPT,
            user_prompt="hi",
            temperature=0.1,
        )

    def test_custom_system_prompt(self, mock_client_cls):
        with patch("sys.argv", ["cli", "-s", "Be brief.", "question"]):
            cli.main()

        mock_client_cls.return_value.chat.assert_any_call(
            system_prompt="Be brief.",
            user_prompt="question",
            temperature=0.7,
        )

    def test_invalid_model_rejected(self):
        with patch("sys.argv", ["cli", "-m", "nonexistent-model", "hi"]):
            with pytest.raises(SystemExit) as exc_info:
                cli.main()
        assert exc_info.value.code == 2

    def test_missing_prompt_rejected(self):
        with patch("sys.argv", ["cli"]):
            with pytest.raises(SystemExit) as exc_info:
                cli.main()
        assert exc_info.value.code == 2

    def test_mode_async_dispatches_to_run_async(self):
        with patch("llm_client.cli.run_async") as mock_run_async:
            mock_run_async.return_value = None
            with patch("llm_client.cli.asyncio.run") as mock_asyncio_run:
                with patch("sys.argv", ["cli", "--mode", "async", "hello"]):
                    cli.main()
            mock_asyncio_run.assert_called_once()


class TestRunSync:
    @patch("llm_client.cli.OllamaClient")
    def test_single_prompt(self, mock_cls):
        mock_cls.return_value.chat.return_value = "The answer is 42."

        with patch("builtins.print") as mock_print:
            cli.run_sync(["what is 6*7?"], "model", "sys", 0.7)

        mock_cls.return_value.chat.assert_any_call(
            system_prompt="sys", user_prompt="what is 6*7?", temperature=0.7
        )
        mock_print.assert_any_call("The answer is 42.")

    @patch("llm_client.cli.OllamaClient")
    def test_multiple_prompts(self, mock_cls):
        mock_cls.return_value.chat.side_effect = ["r1", "r2", "r3"]

        with patch("builtins.print"):
            cli.run_sync(["p1", "p2", "p3"], "model", "sys", 0.7)

        assert mock_cls.return_value.chat.call_count == 3


class TestRunAsync:
    async def test_single_prompt(self, mock_async_client_cls):
        with patch("builtins.print") as mock_print:
            await cli.run_async(["hello"], "model", "sys", 0.7)

        mock_async_client_cls.return_value.chat.assert_any_call(
            system_prompt="sys", user_prompt="hello", temperature=0.7
        )
        mock_print.assert_any_call("async response")

    async def test_multiple_prompts(self, mock_async_client_cls):
        mock_async_client_cls.return_value.chat.side_effect = ["a", "b", "c"]

        with patch("builtins.print"):
            await cli.run_async(["p1", "p2", "p3"], "model", "sys", 0.5)

        assert mock_async_client_cls.return_value.chat.call_count == 3

    async def test_results_printed_in_order(self, mock_async_client_cls):
        mock_async_client_cls.return_value.chat.side_effect = ["first", "second"]

        with patch("builtins.print") as mock_print:
            await cli.run_async(["p1", "p2"], "model", "sys", 0.7)

        printed = [c.args[0] for c in mock_print.call_args_list if c.args]
        assert "first" in printed
        assert "second" in printed
        assert printed.index("first") < printed.index("second")


class TestMainIntegration:
    @patch("builtins.print")
    def test_prints_chat_result(self, mock_print, mock_client_cls):
        mock_client_cls.return_value.chat.return_value = "The answer is 42."

        with patch("sys.argv", ["cli", "what is 6*7?"]):
            cli.main()

        mock_print.assert_any_call("The answer is 42.")   
