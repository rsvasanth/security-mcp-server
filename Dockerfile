# Use Kali Linux as base image
FROM kalilinux/kali-rolling:latest

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Update and install required packages
RUN apt-get update && apt-get install -y \
    # Core utilities
    curl \
    wget \
    git \
    vim \
    net-tools \
    iputils-ping \
    dnsutils \
    # Python and pip
    python3 \
    python3-pip \
    python3-venv \
    # Security tools
    nmap \
    nikto \
    sqlmap \
    wpscan \
    dirb \
    exploitdb \
    # Additional useful tools
    hydra \
    john \
    hashcat \
    metasploit-framework \
    burpsuite \
    gobuster \
    ffuf \
    # Clean up
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user for running the server
RUN useradd -m -s /bin/bash mcp && \
    echo "mcp:mcp" | chpasswd

# Create working directory
WORKDIR /app

# Copy the MCP server file
COPY security_mcp_server.py /app/
COPY requirements.txt /app/

# Install Python dependencies
RUN pip3 install --break-system-packages --no-cache-dir -r requirements.txt

# Set up capabilities for network tools (required for non-root)
RUN setcap cap_net_raw,cap_net_admin,cap_net_bind_service+eip /usr/bin/nmap && \
    setcap cap_net_raw,cap_net_admin+eip /usr/bin/tcpdump 2>/dev/null || true

# Create directories for logs and data
RUN mkdir -p /app/logs /app/data && \
    chown -R mcp:mcp /app

# Update searchsploit database
# NOTE: Commenting out to skip 2.5GB download of exploit papers
# This is optional - the core exploit database is already installed
# You can manually update later inside the container with: searchsploit -u
# RUN searchsploit -u

# Switch to non-root user
USER mcp

# Expose MCP server port (adjust as needed)
EXPOSE 5000

# Set default environment variables
ENV ALLOWED_NETWORKS="10.0.0.0/8,172.16.0.0/12,192.168.0.0/16"
ENV MAX_TIMEOUT="300"
ENV ENABLE_AGGRESSIVE="false"

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python3 -c "import sys; sys.exit(0)" || exit 1

# Run the MCP server
CMD ["python3", "/app/security_mcp_server.py"]
