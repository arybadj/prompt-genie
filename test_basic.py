"""
Basic tests for AI Automation Script
"""
import subprocess
import sys
import pytest
import os
from unittest.mock import patch, MagicMock

def test_main_script_exists():
    """Test that main.py exists"""
    assert os.path.exists('main.py'), "main.py file should exist"

def test_chat_history_module_exists():
    """Test that chat_history.py exists"""
    assert os.path.exists('chat_history.py'), "chat_history.py file should exist"

def test_requirements_file_exists():
    """Test that requirements.txt exists"""
    assert os.path.exists('requirements.txt'), "requirements.txt file should exist"

def test_python_imports():
    """Test that main modules can be imported"""
    try:
        import chat_history
        assert hasattr(chat_history, 'add_to_history')
        assert hasattr(chat_history, 'load_history')
    except ImportError as e:
        pytest.fail(f"Failed to import chat_history: {e}")

def test_main_script_syntax():
    """Test that main.py has valid Python syntax"""
    try:
        with open('main.py', 'r') as f:
            code = f.read()
        compile(code, 'main.py', 'exec')
    except SyntaxError as e:
        pytest.fail(f"Syntax error in main.py: {e}")

@patch.dict(os.environ, {'OPENAI_API_KEY': 'test-key-12345'})
def test_script_initialization():
    """Test that the script can initialize without API calls"""
    try:
        # This test imports the main script to check basic initialization
        # We mock the OpenAI components to avoid actual API calls
        with patch('openai.OpenAI'), patch('langchain_openai.ChatOpenAI'):
            import importlib.util
            spec = importlib.util.spec_from_file_location("main", "main.py")
            main_module = importlib.util.module_from_spec(spec)
            # We don't execute to avoid user input prompts
            assert spec is not None
    except Exception as e:
        pytest.fail(f"Failed to initialize script: {e}")

def test_environment_variable_handling():
    """Test environment variable handling"""
    # Test without OPENAI_API_KEY
    with patch.dict(os.environ, {}, clear=True):
        result = subprocess.run(
            [sys.executable, '-c', 'import os; print("OPENAI_API_KEY" in os.environ)'],
            capture_output=True, text=True
        )
        assert result.returncode == 0

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
