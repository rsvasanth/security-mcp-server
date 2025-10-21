#!/bin/bash

# Security Tools MCP Server - Build and Run Script
# For educational and authorized testing only

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_color() {
    color=$1
    message=$2
    echo -e "${color}${message}${NC}"
}

# Display banner and warning
clear
print_color "$RED" "╔══════════════════════════════════════════════════════════════╗"
print_color "$RED" "║           SECURITY TOOLS MCP SERVER - SETUP                 ║"
print_color "$RED" "║                                                              ║"
print_color "$RED" "║  ⚠️  WARNING: FOR AUTHORIZED TESTING ONLY  ⚠️                ║"
print_color "$RED" "║                                                              ║"
print_color "$RED" "║  This tool should only be used on systems you own or have   ║"
print_color "$RED" "║  explicit written permission to test. Unauthorized testing  ║"
print_color "$RED" "║  is illegal and unethical.                                  ║"
print_color "$RED" "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Confirmation prompt
print_color "$YELLOW" "By continuing, you confirm that you will only use this tool for:"
echo "  - Testing systems you own"
echo "  - Authorized penetration testing with written permission"
echo "  - Educational purposes in controlled environments"
echo ""
read -p "Do you understand and agree to use this tool responsibly? (yes/no): " confirmation

if [ "$confirmation" != "yes" ]; then
    print_color "$RED" "Setup cancelled. Please only use this tool for authorized testing."
    exit 1
fi

# Check for Docker
if ! command -v docker &> /dev/null; then
    print_color "$RED" "Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    print_color "$YELLOW" "Docker Compose is not installed. Using docker compose command..."
    COMPOSE_CMD="docker compose"
else
    COMPOSE_CMD="docker-compose"
fi

# Setup environment file
if [ ! -f .env ]; then
    print_color "$YELLOW" "Creating .env file from .env.example..."
    cp .env.example .env
    print_color "$GREEN" "✓ .env file created"
    echo ""
    print_color "$YELLOW" "Please edit .env file to configure your allowed networks!"
    print_color "$YELLOW" "Default allows only private networks (RFC1918)."
    echo ""
    read -p "Press Enter to continue after reviewing .env file..."
fi

# Create necessary directories
print_color "$GREEN" "Creating required directories..."
mkdir -p logs data wordlists
print_color "$GREEN" "✓ Directories created"

# Build options
echo ""
print_color "$YELLOW" "Select an option:"
echo "1) Build and run the container"
echo "2) Build only"
echo "3) Run existing container"
echo "4) Stop container"
echo "5) View logs"
echo "6) Remove container and images"
echo "7) Run interactive shell in container"
read -p "Enter option (1-7): " option

case $option in
    1)
        print_color "$GREEN" "Building and starting Security MCP Server..."
        $COMPOSE_CMD up --build -d
        print_color "$GREEN" "✓ Server is running on port 5000"
        print_color "$YELLOW" "View logs with: docker-compose logs -f"
        ;;
    2)
        print_color "$GREEN" "Building Docker image..."
        $COMPOSE_CMD build
        print_color "$GREEN" "✓ Build complete"
        ;;
    3)
        print_color "$GREEN" "Starting Security MCP Server..."
        $COMPOSE_CMD up -d
        print_color "$GREEN" "✓ Server is running on port 5000"
        ;;
    4)
        print_color "$YELLOW" "Stopping container..."
        $COMPOSE_CMD down
        print_color "$GREEN" "✓ Container stopped"
        ;;
    5)
        print_color "$GREEN" "Showing logs (Ctrl+C to exit)..."
        $COMPOSE_CMD logs -f
        ;;
    6)
        print_color "$RED" "This will remove all containers and images."
        read -p "Are you sure? (yes/no): " confirm_remove
        if [ "$confirm_remove" == "yes" ]; then
            $COMPOSE_CMD down --rmi all -v
            print_color "$GREEN" "✓ Cleanup complete"
        fi
        ;;
    7)
        print_color "$GREEN" "Opening shell in container..."
        docker exec -it security-mcp-server /bin/bash
        ;;
    *)
        print_color "$RED" "Invalid option"
        exit 1
        ;;
esac

echo ""
print_color "$GREEN" "════════════════════════════════════════════════════════════════"
print_color "$GREEN" "Setup complete! Remember to use this tool responsibly."
print_color "$GREEN" "════════════════════════════════════════════════════════════════"
