"""
Testinfra configuration for beancount-fava Docker image tests.
"""

import pytest
import subprocess
import os


def pytest_configure(config):
    """Configure pytest for Testinfra tests."""
    # Add custom markers
    config.addinivalue_line(
        "markers", "packages: mark test as package installation test"
    )
    config.addinivalue_line(
        "markers", "commands: mark test as command availability test"
    )
    config.addinivalue_line(
        "markers", "web_interface: mark test as web interface test"
    )


@pytest.fixture(scope="session")
def docker_image():
    """Fixture to ensure Docker image exists before running tests."""
    image_name = "ghcr.io/c-vigo/beancount-fava:latest"

    # Check if image exists
    result = subprocess.run(
        ["podman", "image", "exists", image_name],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        pytest.fail(f"Docker image {image_name} not found. Please build it first with 'make build'")

    return image_name


@pytest.fixture(scope="session")
def test_container(docker_image):
    """Fixture to start a test container for the session."""
    container_name = "test-beancount-fava-testinfra-session"

    # Clean up any existing container with this name
    subprocess.run(["podman", "stop", container_name], check=False)
    subprocess.run(["podman", "rm", container_name], check=False)

    # Start container
    subprocess.run([
        "podman", "run", "-d",
        "--name", container_name,
        docker_image,
        "tail", "-f", "/dev/null"  # Keep container running
    ], check=True)

    yield container_name

    # Cleanup
    subprocess.run(["podman", "stop", container_name], check=False)
    subprocess.run(["podman", "rm", container_name], check=False)


@pytest.fixture
def host(test_container):
    """Fixture to provide host connection to the test container."""
    # Import testinfra here to avoid circular imports
    import testinfra

    # Create a host connection to the running container using podman
    return testinfra.get_host(f"podman://{test_container}")
