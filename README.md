# Beancount Fava Development Container

A Docker image containing [Beancount](https://beancount.github.io/) and [Fava](https://beancount.github.io/fava/) with development tools for building and testing beancount-fava applications.

## Features

- **Python 3.12** slim base image
- **Beancount** double-entry bookkeeping system (v3.1.0)
- **Fava** web interface (v1.30.5)
- **Development tools**: ruff, mypy, pytest, pre-commit, hadolint, shellcheck
- **Pinned package versions** for reproducible builds
- **Git and GPG support** for secure operations
- **Local development environment** with virtual environment
- **Optimized for both development and production**

## Quick Start

### Using Docker

```bash
docker run -d \
  --name beancount-fava \
  -p 5000:5000 \
  -v /path/to/your/beancount/files:/workspace \
  ghcr.io/c-vigo/beancount-fava:latest
```

### Using Podman

```bash
podman run -d \
  --name beancount-fava \
  -p 5000:5000 \
  -v /path/to/your/beancount/files:/workspace \
  ghcr.io/c-vigo/beancount-fava:latest
```

## Usage

### Development Environment

```bash
# Run the development container
podman run -it --rm \
  -v $(pwd):/workspace \
  -p 5000:5000 \
  ghcr.io/c-vigo/beancount-fava:latest

# Inside the container, you can:
# - Run pre-commit hooks: precommit
# - Run linting: ruff check .
# - Run type checking: mypy .
# - Run tests: pytest
# - Start Fava: fava --host 0.0.0.0 --port 5000 /workspace/your-file.beancount
```

### Production Use

1. **Access Fava**: Open your browser and navigate to `http://localhost:5000`
2. **Mount your beancount files**: The container expects beancount files in the mounted volume at `/workspace`
3. **Default file**: Fava will look for `.beancount` files in the mounted directory

## Building the Image

### Prerequisites

- Docker or Podman
- hadolint (for linting):
  ```bash
  curl -L https://github.com/hadolint/hadolint/releases/latest/download/hadolint-Linux-x86_64 -o /usr/local/bin/hadolint
  chmod +x /usr/local/bin/hadolint
  ```

### Build Commands

This project includes a Makefile for easy building and pushing:

```bash
# Show available commands
make help

# Build the image locally
make build

# Test the image
make test

# Login to GHCR (requires GITHUB_TOKEN)
make login

# Push to GHCR
make push

# Test, build and push in one command
make all

# Clean up local images
make clean
```

#### Manual Commands

If you prefer manual commands:

```bash
# Build and tag
podman build -t ghcr.io/c-vigo/beancount-fava:latest .
podman tag ghcr.io/c-vigo/beancount-fava:latest ghcr.io/c-vigo/beancount-fava:v1.0.0

# Login to GHCR
echo $GITHUB_TOKEN | podman login ghcr.io -u carlosvigo --password-stdin

# Push to GHCR
podman push ghcr.io/c-vigo/beancount-fava:latest
podman push ghcr.io/c-vigo/beancount-fava:v1.0.0
```

## Development

### Local Development Setup

This project includes development tools for code quality and testing.

#### Quick Setup

```bash
# Run the setup script (requires Python 3.12+)
./setup-dev.sh

# Activate the virtual environment
source venv/bin/activate
```

#### Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install development dependencies
pip install -e ".[dev]"

# Install test dependencies
pip install -e ".[test]"

# Install hadolint (system dependency)
curl -L https://github.com/hadolint/hadolint/releases/latest/download/hadolint-Linux-x86_64 -o /usr/local/bin/hadolint
chmod +x /usr/local/bin/hadolint

# Install pre-commit hooks
pre-commit install
```

### Pre-commit Hooks

This project uses pre-commit hooks for code quality. Install them:

```bash
# Install pre-commit
pip install pre-commit

# Install the git hook scripts
pre-commit install

# Run against all files
pre-commit run --all-files
```

### Testing

The project includes comprehensive Testinfra tests for the Docker image:

```bash
# Run all tests
make test

# Install test dependencies
pip install -e ".[test]"
```

**Test Coverage:**
- ✅ **Package Installation** - Python packages, system tools, development tools
- ✅ **Command Availability** - Fava, development tools, Python version
- ✅ **File System** - Workspace directory, permissions, configuration files
- ✅ **Web Interface** - Fava functionality, file parsing, error handling
- ✅ **Environment** - Environment variables, aliases, port exposure
- ✅ **Containerfile Linting** - Hadolint compliance

### Linting

The project includes:
- **hadolint**: Containerfile linting (passes all checks)
- **yamllint**: YAML file linting
- **pre-commit hooks**: Various code quality checks

## Configuration

### Environment Variables

- `FAVA_HOST`: Host to bind to (default: `0.0.0.0`)
- `FAVA_PORT`: Port to bind to (default: `5000`)

### Volume Mounts

- `/workspace`: Directory containing your beancount files

## Security

- Minimal base image (python:3.12-slim)
- No unnecessary packages installed
- Pinned package versions for security
- Git and GPG support for secure operations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run pre-commit hooks: `pre-commit run --all-files`
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
