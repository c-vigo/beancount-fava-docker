FROM python:3.12-slim

# Add metadata
LABEL maintainer="Carlos Vigo <carviher1990@gmail.com>"
LABEL description="Beancount and Fava Development Environment Image"
LABEL version="1.0.0"

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    gnupg2 \
    openssh-client \
    shellcheck \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip install --no-cache-dir \
    beancount==3.1.0 \
    fava==1.30.5 \
    && rm -rf /root/.cache/pip

# Install development tools in Python 3.12
RUN pip install --no-cache-dir \
    pre-commit==3.6.0 \
    ruff==0.3.0 \
    mypy==1.8.0 \
    pytest==8.0.0 \
    pytest-cov==4.1.0 \
    yamllint==1.35.1

# Install hadolint
RUN curl -fsSL https://github.com/hadolint/hadolint/releases/download/v2.12.0/hadolint-Linux-x86_64 -o /usr/local/bin/hadolint && \
    chmod +x /usr/local/bin/hadolint

# Create workspace directory
RUN mkdir -p /workspace
WORKDIR /workspace

# Set environment variables
ENV PYTHONUNBUFFERED="1"
ENV IN_CONTAINER="true"
ENV PRE_COMMIT_HOME="/workspace/.pre-commit-cache"
ENV RUFF_CACHE_DIR="/workspace/.ruff_cache"
ENV MYPY_CACHE_DIR="/workspace/.mypy_cache"

# Initialize pyenv and create shortcuts
RUN echo 'alias precommit="python -m pre_commit run"' >> /root/.bashrc

# Expose Fava's default port
EXPOSE 5000

# Load environment variables from config.env
RUN echo "if [ -f \"/workspace/config.env\" ]; then export \"\$(grep -v \"^#\" /workspace/config.env | xargs)\"; fi" >> /root/.bashrc


# Default command
CMD ["/bin/bash"]
