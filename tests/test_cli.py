import pytest
from unittest.mock import patch, MagicMock

from llm_client import cli
from llm_client.client import DEFAULT_MODEL


@pytest.fixture
def mock_client_cls():
    with patch("llm_client.cli.OllamaClient") as m:
        m.return_value.chat.return_value = "response"
        yield m


class TestArgumentParsing:
    def test_defaults(self, mock_client_cls):
        with patch("sys.argv", ["cli", "hello"]):
            cli.main()

        mock_client_cls.assert_called_once_with(model=DEFAULT_MODEL)
        mock_client_cls.return_value.chat.assert_called_once_with(
            cli.DEFAULT_SYSTEM_PROMPT, "hello", temperature=cli.DEFAULT_TEMPERATURE
        )

    def test_custom_temperature(self, mock_client_cls):
        with patch("sys.argv", ["cli", "-t", "0.1", "hi"]):
            cli.main()

        mock_client_cls.return_value.chat.assert_called_once_with(
            cli.DEFAULT_SYSTEM_PROMPT, "hi", temperature=0.1
        )

    def test_custom_system_prompt(self, mock_client_cls):
        with patch("sys.argv", ["cli", "-s", "Be brief.", "question"]):
            cli.main()

        mock_client_cls.return_value.chat.assert_called_once_with(
            "Be brief.", "question", temperature=0.7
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

class TestMainIntegration:
    @patch("builtins.print")
    def test_prints_chat_result(self, mock_print, mock_client_cls):
        mock_client_cls.return_value.chat.return_value = "The answer is 42."

        with patch("sys.argv", ["cli", "what is 6*7?"]):
            cli.main()

        mock_print.assert_called_once_with("The answer is 42.")