# Variables
IMAGE_NAME = ghcr.io/c-vigo/beancount-fava
VERSION = 1.0.0
LATEST_TAG = $(IMAGE_NAME):latest
VERSION_TAG = $(IMAGE_NAME):v$(VERSION)

# Default target
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  build      - Build the Docker image"
	@echo "  push       - Push latest and versioned tags to GHCR"
	@echo "  login      - Login to GitHub Container Registry"
	@echo "  clean      - Remove local images"
	@echo "  test       - Run Testinfra image tests (industry standard)"
	@echo "  all        - Test, build and push (requires login)"

# Build the image
.PHONY: build
build:
	@echo "Building $(LATEST_TAG)..."
	podman build -t $(LATEST_TAG) .
	podman tag $(LATEST_TAG) $(VERSION_TAG)
	@echo "Built $(LATEST_TAG) and $(VERSION_TAG)"

# Login to GHCR
.PHONY: login
login:
	@echo "Logging in to GitHub Container Registry..."
	@if [ -z "$(GITHUB_TOKEN)" ]; then \
		echo "Error: GITHUB_TOKEN environment variable not set"; \
		echo "Please set it in your .env file or export it"; \
		exit 1; \
	fi
	echo $(GITHUB_TOKEN) | podman login ghcr.io -u carlosvigo --password-stdin

# Push images to GHCR
.PHONY: push
push:
	@echo "Pushing images to GHCR..."
	podman push $(LATEST_TAG)
	podman push $(VERSION_TAG)
	@echo "Pushed $(LATEST_TAG) and $(VERSION_TAG)"

# Test, build and push (requires login)
.PHONY: all
all: test build push

# Clean local images
.PHONY: clean
clean:
	@echo "Removing local images..."
	podman rmi $(LATEST_TAG) $(VERSION_TAG) 2>/dev/null || true
	@echo "Cleaned up local images"

# Show image info
.PHONY: info
info:
	@echo "Image: $(LATEST_TAG)"
	@echo "Version: $(VERSION_TAG)"
	@echo "Containerfile: Containerfile"

# Test the image (Testinfra tests - industry standard)
.PHONY: test
test:
	@echo "Running Testinfra image tests..."
	./tests/run_tests.sh
