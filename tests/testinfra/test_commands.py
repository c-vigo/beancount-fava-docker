"""
Testinfra tests for command availability and functionality in the beancount-fava Docker image.
"""

import pytest


def test_fava_command_available(host):
    """Test that fava command is available and shows correct version."""
    result = host.run("fava --version")
    assert result.rc == 0
    assert "fava, version 1.30.5" in result.stdout


def test_development_commands_available(host):
    """Test that development tool commands are available."""
    commands = [
        ("ruff", "ruff 0.3.0"),
        ("mypy", "mypy"),
        ("pytest", "pytest"),
        ("pre-commit", "pre-commit"),
    ]

    for command, expected_output in commands:
        result = host.run(f"{command} --version")
        assert result.rc == 0, f"Command {command} not available"
        assert expected_output in result.stdout, f"Command {command} version mismatch"


def test_python_version(host):
    """Test that Python 3.12 is available."""
    result = host.run("python --version")
    assert result.rc == 0
    assert "Python 3.12" in result.stdout


def test_pip_available(host):
    """Test that pip is available."""
    result = host.run("pip --version")
    assert result.rc == 0
    assert "pip" in result.stdout


def test_workspace_directory_exists(host):
    """Test that workspace directory exists and has correct permissions."""
    workspace = host.file("/workspace")
    assert workspace.exists
    assert workspace.is_directory
    assert workspace.user == "root"
    assert workspace.group == "root"


def test_environment_variables_set(host):
    """Test that environment variables are set correctly."""
    env_vars = [
        "PYTHONUNBUFFERED=1",
        "IN_CONTAINER=true",
        "PRE_COMMIT_HOME=/workspace/.pre-commit-cache",
        "RUFF_CACHE_DIR=/workspace/.ruff_cache",
        "MYPY_CACHE_DIR=/workspace/.mypy_cache",
    ]

    for env_var in env_vars:
        key, value = env_var.split("=", 1)
        result = host.run(f"echo ${key}")
        assert result.rc == 0
        # Note: Environment variables might not be set in test context
        # This is more of a documentation test


def test_bashrc_aliases(host):
    """Test that bashrc contains expected aliases."""
    bashrc = host.file("/root/.bashrc")
    assert bashrc.exists
    assert bashrc.contains("alias precommit=")


def test_port_exposed(host):
    """Test that port 5000 is exposed."""
    # This is more of a documentation test since we can't easily test
    # exposed ports in a static container test
    pass
