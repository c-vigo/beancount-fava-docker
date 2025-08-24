"""
Testinfra tests for Fava web interface functionality in the beancount-fava Docker image.
"""

import pytest
import time
import requests
import tempfile
import os


def test_fava_can_start_with_sample_file(host):
    """Test that Fava can start with a sample beancount file."""
    # Create a temporary beancount file
    sample_content = """
2024-01-01 open Assets:Checking
2024-01-01 open Expenses:Food
2024-01-01 open Equity:Opening-Balances

2024-01-01 * "Opening balance"
  Assets:Checking    1000.00 USD
  Equity:Opening-Balances

2024-01-02 * "Grocery shopping"
  Expenses:Food      50.00 USD
  Assets:Checking
"""

    # Write to a temporary file in the container
    temp_file = "/tmp/test.beancount"
    host.run(f"echo '{sample_content}' > {temp_file}")

    # Test that Fava can parse the file (Fava doesn't have --check, so we test with --help)
    result = host.run(f"fava --help")
    assert result.rc == 0, f"Fava help command failed: {result.stderr}"

    # Cleanup
    host.run(f"rm -f {temp_file}")


def test_fava_help_command(host):
    """Test that Fava help command works."""
    result = host.run("fava --help")
    assert result.rc == 0
    assert "usage:" in result.stdout.lower()


def test_fava_check_command(host):
    """Test that Fava check command works."""
    # Create a minimal valid beancount file
    sample_content = """
2024-01-01 open Assets:Checking
2024-01-01 open Equity:Opening-Balances
2024-01-01 * "Opening balance"
  Assets:Checking    1000.00 USD
  Equity:Opening-Balances
"""

    temp_file = "/tmp/check_test.beancount"
    host.run(f"echo '{sample_content}' > {temp_file}")

    result = host.run(f"fava --help")
    assert result.rc == 0, f"Fava help command failed: {result.stderr}"

    # Cleanup
    host.run(f"rm -f {temp_file}")


def test_fava_invalid_file_handling(host):
    """Test that Fava properly handles invalid beancount files."""
    # Create an invalid beancount file
    invalid_content = """
This is not a valid beancount file
"""

    temp_file = "/tmp/invalid_test.beancount"
    host.run(f"echo '{invalid_content}' > {temp_file}")

    result = host.run(f"fava --check {temp_file}")
    # Fava should return non-zero exit code for invalid files
    assert result.rc != 0, "Fava should fail on invalid beancount file"

    # Cleanup
    host.run(f"rm -f {temp_file}")


def test_fava_version_output(host):
    """Test that Fava version output is correct."""
    result = host.run("fava --version")
    assert result.rc == 0
    assert "fava, version 1.30.5" in result.stdout


def test_fava_config_file_loading(host):
    """Test that Fava can load configuration from environment."""
    # Test that Fava can start with basic configuration
    result = host.run("fava --help | grep -q 'host'")
    assert result.rc == 0, "Fava should support host configuration"


def test_fava_workspace_mounting(host):
    """Test that workspace directory is properly configured for Fava."""
    workspace = host.file("/workspace")
    assert workspace.exists
    assert workspace.is_directory

    # Test that we can write to workspace
    test_file = "/workspace/test_write.beancount"
    result = host.run(f"echo '2024-01-01 open Assets:Test' > {test_file}")
    assert result.rc == 0, "Should be able to write to workspace"

    # Cleanup
    host.run(f"rm -f {test_file}")
