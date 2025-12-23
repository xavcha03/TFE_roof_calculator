# Base image: NVIDIA NGC TensorFlow container
FROM nvcr.io/nvidia/tensorflow:25.02-tf2-py3

# Avoid interactive prompts during build
ENV DEBIAN_FRONTEND=noninteractive

# Set working directory (will be mounted at runtime too)
WORKDIR /workspace

# Optional: install extra OS packages (uncomment if needed)
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     git curl vim \
#   && rm -rf /var/lib/apt/lists/*

# Copy dependency files first to leverage Docker layer caching
COPY requirements.txt /tmp/requirements.txt

# Install Python dependencies
RUN python -m pip install --upgrade pip && \
    python -m pip install -r /tmp/requirements.txt && \
    python -m pip cache purge

# Expose Jupyter port
EXPOSE 8888

# Default command: start JupyterLab
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
