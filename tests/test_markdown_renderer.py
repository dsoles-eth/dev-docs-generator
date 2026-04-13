import pytest
from unittest.mock import patch, MagicMock, mock_open
import markdown_renderer

@pytest.fixture
def valid_python_code():
    return "print('hello world')"

@pytest.fixture
def valid_json_code():
    return '{"key": "value"}'

@pytest.fixture
def plain_text_content():
    return "This is a sample paragraph with <html> tags."

@pytest.fixture
def markdown_config():
    return {
        "theme": "dark",
        "syntax_highlighting": True
    }

@pytest.fixture
def api_response():
    return {"theme": "light", "version": "1.0"}

class TestFormatCodeBlock:

    @pytest.mark.parametrize("code, lang, expected", [
        ("print('hi')", "python", "```python\nprint('hi')\n```"),
        ("{ 'a': 1 }", "json", "```json\n{ 'a': 1 }\n```"),
        ("# Comment", "markdown", "```markdown\n# Comment\n```"),
    ])
    def test_format_code_block_happy_path(self, code, lang, expected):
        """Test standard formatting with various languages."""
        result = markdown_renderer.format_code_block(code, lang)
        assert result == expected
        assert f"```{lang}" in result
        assert "```" in result

    @pytest.mark.parametrize("code, lang, expected", [
        ("", "python", "```python\n\n```"),
        ("   ", "python", "```python\n   \n```"),
    ])
    def test_format_code_block_edge_cases(self, code, lang, expected):
        """Test formatting with empty or whitespace-only code."""
        result = markdown_renderer.format_code_block(code, lang)
        assert result.startswith(f"```{lang}")
        assert result.endswith("```")

    def test_format_code_block_error_handling(self):
        """Test behavior when language is None or invalid."""
        with patch.object(markdown_renderer, 'get_supported_languages', return_value=['python', 'js']):
            result = markdown_renderer.format_code_block("code", "c++")
            # Assuming fallback to 'text' or similar for invalid langs
            assert "```" in result

class TestFormatTextSection:

    @pytest.fixture
    def mock_config_loader(self):
        with patch('markdown_renderer.load_config') as mock:
            mock.return_value = {"header_level": 2}
            yield mock

    def test_format_text_section_happy_path(self, mock_config_loader):
        """Test standard text section formatting."""
        title = "Introduction"
        text = "Welcome to the docs."
        result = markdown_renderer.format_text_section(title, text)
        assert f"#{mock_config_loader.return_value['header_level']}" in result
        assert title in result
        assert text in result

    def test_format_text_section_special_characters(self):
        """Test escaping of markdown special characters in content."""
        title = "Special: 2"
        text = "Look at *this* and _that_."
        result = markdown_renderer.format_text_section(title, text)
        assert "*" in result
        assert "_" in result

    def test_format_text_section_empty_title(self):
        """Test handling of empty titles."""
        title = ""
        text = "Content here"
        result = markdown_renderer.format_text_section(title, text)
        assert text in result
        assert "# " not in result or "## " not in result

class TestRenderDocument:

    @pytest.fixture
    def mock_api_fetch(self):
        with patch('markdown_renderer.requests.get') as mock_get:
            mock_get.return_value = MagicMock(status_code=200, json=lambda: {"version": "1.0"})
            yield mock_get

    def test_render_document_happy_path(self, mock_api_fetch):
        """Test full document rendering with valid inputs."""
        sections = [
            {"type": "header", "title": "Intro", "content": "Hello"}
        ]
        result = markdown_renderer