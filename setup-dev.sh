#!/bin/bash

# Setup script for local development environment

set -e

echo "Setting up development environment..."

# Check if Python 3.12+ is available
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.12"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "Error: Python 3.12+ is required, found $python_version"
    exit 1
fi

echo "✓ Python $python_version detected"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install development dependencies
echo "Installing development dependencies..."
pip install -e ".[dev]"

# Install hadolint if not present
if ! command -v hadolint &> /dev/null; then
    echo "Installing hadolint..."
    curl -L https://github.com/hadolint/hadolint/releases/latest/download/hadolint-Linux-x86_64 -o /tmp/hadolint
    chmod +x /tmp/hadolint
    sudo mv /tmp/hadolint /usr/local/bin/hadolint
    echo "✓ hadolint installed"
else
    echo "✓ hadolint already installed"
fi

# Install pre-commit hooks
echo "Installing pre-commit hooks..."
pre-commit install

# Initialize pre-commit environments (downloads tools without running)
echo "Initializing pre-commit environments..."
pre-commit install-hooks

echo ""
echo "✓ Development environment setup complete!"
echo ""
echo "To activate the environment:"
echo "  source venv/bin/activate"
echo ""
echo "To run pre-commit hooks:"
echo "  pre-commit run --all-files"
echo ""
echo "To run pre-commit hooks on specific files:"
echo "  pre-commit run --files <filename>"
echo ""
