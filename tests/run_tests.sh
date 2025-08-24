#!/bin/bash

# Testinfra test runner for beancount-fava Docker image

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
IMAGE_NAME="ghcr.io/c-vigo/beancount-fava:latest"
CONTAINER_NAME="test-beancount-fava-testinfra-runner"

echo -e "${BLUE}🚀 Starting Testinfra tests for beancount-fava Docker image${NC}"
echo "================================================================"

# Function to print colored output
print_status() {
    local status=$1
    local message=$2
    case $status in
        "info")
            echo -e "${BLUE}ℹ️  $message${NC}"
            ;;
        "success")
            echo -e "${GREEN}✅ $message${NC}"
            ;;
        "warning")
            echo -e "${YELLOW}⚠️  $message${NC}"
            ;;
        "error")
            echo -e "${RED}❌ $message${NC}"
            ;;
    esac
}

# Function to cleanup containers
cleanup() {
    print_status "info" "Cleaning up test containers..."
    podman stop $CONTAINER_NAME 2>/dev/null || true
    podman rm $CONTAINER_NAME 2>/dev/null || true
    podman stop test-beancount-fava-testinfra-session 2>/dev/null || true
    podman rm test-beancount-fava-testinfra-session 2>/dev/null || true
}

# Set up cleanup on exit
trap cleanup EXIT

# Check prerequisites
print_status "info" "Checking prerequisites..."

# Check if podman is available
if ! command -v podman &> /dev/null; then
    print_status "error" "podman is not installed or not in PATH"
    exit 1
fi

# Check if image exists
if ! podman image exists $IMAGE_NAME; then
    print_status "error" "Image $IMAGE_NAME not found. Please build it first with 'make build'"
    exit 1
fi

# Check if virtual environment is activated
if [[ "$VIRTUAL_ENV" == "" ]]; then
    print_status "warning" "Virtual environment not activated. Activating..."
    source venv/bin/activate
fi

# Install test dependencies if needed
print_status "info" "Installing test dependencies..."
pip install -e ".[test]"

print_status "success" "Prerequisites check passed"

# Note: Container will be created by pytest fixtures
print_status "info" "Test container will be created by pytest fixtures..."

# Run Testinfra tests
print_status "info" "Running Testinfra tests..."
cd "$(dirname "$0")/.."

# Run tests
pytest tests/testinfra/ \
    --tb=short \
    -v

if [ $? -eq 0 ]; then
    print_status "success" "All Testinfra tests passed!"
    echo ""
    print_status "info" "Image is ready for deployment to GHCR"
    echo ""
    print_status "info" "Next steps:"
    echo "  1. make login    # Login to GHCR"
    echo "  2. make push     # Push the image"
    echo "  3. make all      # Build and push in one command"
else
    print_status "error" "Some Testinfra tests failed. Please fix issues before deployment."
    exit 1
fi
