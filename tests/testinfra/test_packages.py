"""
Testinfra tests for package installation in the beancount-fava Docker image.
"""

import pytest


def test_python_packages_installed(host):
    """Test that required Python packages are installed."""
    # Test beancount
    result = host.run("pip show beancount")
    assert result.rc == 0
    assert "Version: 3.1.0" in result.stdout

    # Test fava
    result = host.run("pip show fava")
    assert result.rc == 0
    assert "Version: 1.30.5" in result.stdout


def test_development_tools_installed(host):
    """Test that development tools are installed."""
    dev_tools = [
        ("pre-commit", "3.6.0"),
        ("ruff", "0.3.0"),
        ("mypy", "1.8.0"),
        ("pytest", "8.0.0"),
        ("pytest-cov", "4.1.0"),
        ("yamllint", "1.35.1"),
    ]

    for tool, version in dev_tools:
        result = host.run(f"pip show {tool}")
        assert result.rc == 0, f"Tool {tool} not found"
        assert f"Version: {version}" in result.stdout, f"Tool {tool} version mismatch"


def test_system_tools_installed(host):
    """Test that system tools are installed."""
    system_tools = [
        "curl",
        "git",
        "gnupg2",
        "openssh-client",
        "shellcheck",
    ]

    for tool in system_tools:
        assert host.package(tool).is_installed, f"System tool {tool} not installed"


def test_hadolint_installed(host):
    """Test that hadolint is installed and executable."""
    hadolint = host.file("/usr/local/bin/hadolint")
    assert hadolint.exists
    assert hadolint.is_file
    assert hadolint.mode == 0o755

    # Test version
    result = host.run("hadolint --version")
    assert result.rc == 0
    assert "Haskell Dockerfile Linter 2.12.0" in result.stdout
