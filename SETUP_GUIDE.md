# SETUP GUIDE: Security MCP Server with Docker Desktop, VS Code & Copilot

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Docker Desktop Setup](#docker-desktop-setup)
3. [VS Code Integration with GitHub Copilot](#vs-code-integration)
4. [Codeium Desktop Setup](#codeium-desktop-setup)
5. [Quick Start Commands](#quick-start-commands)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, ensure you have:

### Required Software
- **Docker Desktop** (Mac/Windows/Linux)
  - [Download Docker Desktop](https://www.docker.com/products/docker-desktop)
  - Minimum: 4GB RAM allocated to Docker
  - Recommended: 8GB RAM for comfortable testing

- **VS Code**
  - [Download VS Code](https://code.visualstudio.com)
  - Free and lightweight code editor

### Recommended Tools
- **GitHub Copilot Extension** (for VS Code)
  - Requires GitHub account (free tier available)
  - [GitHub Copilot](https://github.com/features/copilot)

- **Codeium Desktop**
  - Free AI code completion
  - [Codeium](https://codeium.com)

### Learning Resources
- Basic understanding of terminal/command line
- Familiarity with networking concepts (optional but helpful)

---

## Docker Desktop Setup

### Step 1: Install Docker Desktop

**macOS:**
```bash
# Using Homebrew (recommended)
brew install docker

# Or download from Docker website
# https://www.docker.com/products/docker-desktop
```

**Verify Installation:**
```bash
docker --version
docker-compose --version
```

### Step 2: Allocate Sufficient Resources

1. Open Docker Desktop
2. Go to Preferences → Resources
3. Set:
   - **CPUs**: 4 cores (minimum 2)
   - **Memory**: 8GB (minimum 4GB)
   - **Disk Image Size**: 50GB (minimum 20GB)
4. Click "Apply & Restart"

### Step 3: Configure the MCP Server

```bash
cd /Users/alphaworkz/Desktop/security-mcp-server

# Copy environment template
cp .env.example .env

# Edit .env to configure allowed networks
# On macOS, you can use:
nano .env
# or
open .env  # Opens in default editor
```

**Example .env Configuration for Learning:**
```bash
# Your local lab network (example - customize for your setup)
ALLOWED_NETWORKS=192.168.1.0/24,10.0.0.0/8

# Keep aggressive mode OFF while learning
ENABLE_AGGRESSIVE=false

# Logging level
LOG_LEVEL=INFO

# Don't change this for local Docker Desktop setup
MCP_PORT=5000
```

### Step 4: Build and Run with Docker Compose

```bash
# Navigate to project directory
cd /Users/alphaworkz/Desktop/security-mcp-server

# Build the Docker image (first time takes 5-10 minutes)
docker-compose build

# Start the container
docker-compose up -d

# Verify it's running
docker-compose ps

# View logs
docker-compose logs -f
```

**Expected Output:**
```
CONTAINER ID   IMAGE                          STATUS
abc123         security-mcp-server:latest     Up 2 minutes
```

### Step 5: Verify the MCP Server is Running

```bash
# Check if server is accessible
curl http://localhost:5000/health

# View real-time logs
docker-compose logs -f security-mcp

# Enter container shell (for debugging)
docker exec -it security-mcp-server bash
```

### Useful Docker Commands

```bash
# Stop the server
docker-compose down

# Restart the server
docker-compose restart

# Remove everything (images, volumes, containers)
docker-compose down -v --rmi all

# View resource usage
docker stats

# Check container health
docker ps --filter "name=security-mcp"
```

---

## VS Code Integration with GitHub Copilot

### Step 1: Install VS Code Extensions

Open VS Code and install these extensions:

**Option A: Using Command Palette**
```
Press: Cmd+Shift+P (on Mac) or Ctrl+Shift+P (on Windows/Linux)
Type: Extensions: Install Extensions
```

**Recommended Extensions:**

1. **GitHub Copilot** (Official)
   - Publisher: GitHub
   - ID: GitHub.copilot
   - Features: AI code completion, paired programming

2. **GitHub Copilot Chat** (Optional)
   - Publisher: GitHub
   - ID: GitHub.copilot-chat
   - Features: Chat interface for Copilot

3. **Docker** (Recommended)
   - Publisher: Microsoft
   - ID: ms-azuretools.vscode-docker
   - Features: Docker container management from VS Code

4. **Python** (Required for this project)
   - Publisher: Microsoft
   - ID: ms-python.python
   - Features: Python development tools

5. **MCP (Model Context Protocol) Support** (Optional)
   - Publisher: Anthropic
   - ID: anthropic.claude-dev-kit
   - Features: Better MCP server integration

### Step 2: Configure GitHub Copilot

**Sign In to GitHub:**

1. Open VS Code
2. Click Extensions icon (left sidebar)
3. Search for "GitHub Copilot"
4. Click "Install"
5. A popup will ask to sign in with GitHub
6. Authorize the extension
7. Return to VS Code - you're ready to use Copilot!

### Step 3: Enable Copilot in Your Project

Create a `.copilot-config.json` file in your project:

```bash
cat > .copilot-config.json << 'EOF'
{
  "enableCodeCompletion": true,
  "enableChatInterface": true,
  "autoSuggestDelay": 200,
  "excludeFiles": [
    "*.log",
    "node_modules/**",
    ".git/**",
    "__pycache__/**"
  ],
  "systemPrompt": "You are helping with ethical penetration testing education. Always emphasize authorization and legal compliance when suggesting security testing code."
}
EOF
```

### Step 4: Using Copilot with Your MCP Server

**Example: Ask Copilot for Help**

1. Open `security_mcp_server.py`
2. Place cursor and press `Cmd+I` (on Mac) to open Copilot inline chat
3. Ask questions like:
   - "Explain how the nmap_scan function validates targets"
   - "Add a new security tool wrapper for masscan"
   - "Create test cases for the sqlmap_scan function"

**Example Prompts for Learning:**

```python
# Copilot: Explain what this function does
def validate_target(target: str) -> bool:
    """Copilot can explain security concepts here"""
    # ... code ...

# Copilot: Generate docstring for this new function
def gobuster_scan(target_url: str, wordlist: str) -> Dict[str, Any]:
    """
    Copilot will auto-complete this docstring
    """
    pass
```

### Step 5: Advanced Copilot Features

**Chat with Copilot:**
1. Press `Cmd+Shift+I` (Mac) or `Ctrl+Shift+I` (Windows/Linux)
2. Ask questions about the code:
   - "How do I add rate limiting to this tool?"
   - "What security best practices should I implement?"
   - "Explain the input sanitization process"

**Copilot for Code Review:**
```
Ask: "@copilot review this function for security issues"
Ask: "@copilot suggest improvements for this validation logic"
```

---

## Codeium Desktop Setup

### Step 1: Install Codeium

**Via Homebrew (macOS):**
```bash
brew install codeium
```

**Or Download Directly:**
- Visit [codeium.com](https://codeium.com)
- Download Codeium Desktop for macOS
- Follow installation instructions

### Step 2: Install Codeium VS Code Extension

1. Open VS Code
2. Go to Extensions (Cmd+Shift+X on Mac)
3. Search for "Codeium"
4. Install the official Codeium extension
5. Sign in or create a free Codeium account

### Step 3: Configure Codeium in Settings

Open VS Code settings (Code → Preferences → Settings or Cmd+,):

```json
{
  "codeium.enableCodeLens": true,
  "codeium.showCompletionRankings": true,
  "codeium.suggestionDelay": 75,
  "codeium.language.python": {
    "enabled": true,
    "completionDelayMs": 75
  }
}
```

### Step 4: Using Codeium

**Inline Completions:**
- Start typing code and Codeium will suggest completions
- Press `Tab` to accept
- Press `Esc` to reject

**Chat Interface:**
- Click Codeium icon in sidebar
- Ask coding questions
- Get explanations and code suggestions

**Example Usage:**
```python
# Type this and Codeium will suggest the implementation
def create_nmap_security_assessment(
    target: str, 
    include_os_detection: bool = False
):
    # Codeium will suggest the rest
```

---

## Quick Start Commands

### Complete Setup Script (All-in-One)

```bash
#!/bin/bash
cd /Users/alphaworkz/Desktop/security-mcp-server

# 1. Copy environment template
cp .env.example .env
echo "✓ Created .env file"

# 2. Create directories
mkdir -p logs data wordlists
echo "✓ Created directories"

# 3. Build Docker image
echo "Building Docker image (this may take 5-10 minutes)..."
docker-compose build
echo "✓ Docker image built"

# 4. Start container
docker-compose up -d
echo "✓ Container started"

# 5. Wait for health check
sleep 5

# 6. Verify
if docker-compose ps | grep -q "Up"; then
  echo "✅ SUCCESS! Security MCP Server is running on port 5000"
  docker-compose logs | tail -20
else
  echo "❌ Failed to start. Check logs:"
  docker-compose logs
fi
```

### Save as `quick-setup.sh`:
```bash
chmod +x quick-setup.sh
./quick-setup.sh
```

### One-Line Start (After Initial Setup)
```bash
cd /Users/alphaworkz/Desktop/security-mcp-server && docker-compose up -d
```

---

## Testing Your Setup

### Test 1: Verify Docker Container

```bash
# Check container is running
docker ps | grep security-mcp

# View logs
docker-compose logs | head -50
```

### Test 2: Test MCP Server

```bash
# Inside the project directory
python3 test_client.py
```

### Test 3: Run LLM Integration Example

```bash
# Run the LLM integration demo
python3 llm_integration_example.py
```

### Test 4: Quick Python Test

```bash
# Create a quick test
python3 << 'EOF'
import subprocess
import json

# Test if nmap is available
result = subprocess.run(['docker', 'exec', 'security-mcp-server', 'nmap', '--version'], 
                       capture_output=True, text=True)
print("Nmap available in container:", "nmap version" in result.stdout)

# Test if other tools are available
tools = ['nikto', 'sqlmap', 'wpscan', 'dirb', 'searchsploit']
for tool in tools:
    result = subprocess.run(['docker', 'exec', 'security-mcp-server', 'which', tool], 
                           capture_output=True, text=True)
    print(f"{tool}: {'✓' if result.returncode == 0 else '✗'}")
EOF
```

---

## Troubleshooting

### Problem: "Docker command not found"
**Solution:**
```bash
# Install Docker Desktop
brew install docker docker-compose

# Or download from docker.com
```

### Problem: "Not enough memory/CPU allocated"
**Solution:**
1. Open Docker Desktop
2. Preferences → Resources
3. Increase memory to at least 8GB
4. Restart Docker

### Problem: "Port 5000 already in use"
**Solution:**
```bash
# Find what's using port 5000
lsof -i :5000

# Kill the process or use different port in docker-compose.yml
# Then restart:
docker-compose restart
```

### Problem: "Container crashes immediately"
**Solution:**
```bash
# View detailed logs
docker-compose logs -f

# Check if environment variables are correct
cat .env

# Rebuild from scratch
docker-compose down -v --rmi all
docker-compose build --no-cache
docker-compose up
```

### Problem: "Cannot connect to MCP server"
**Solution:**
```bash
# Verify container is running
docker ps | grep security-mcp

# Check logs for errors
docker-compose logs | grep -i error

# Test connectivity
curl -v http://localhost:5000/health

# Try with explicit Docker gateway
curl -v http://host.docker.internal:5000/health  # For Mac/Windows
```

### Problem: "Copilot not suggesting completions"
**Solution:**
1. Make sure GitHub Copilot extension is installed
2. You're signed in (check GitHub icon in sidebar)
3. Open a Python file (Copilot works best with recognized file types)
4. Try typing a docstring comment first - Copilot will suggest code below it

### Problem: "Codeium not showing suggestions"
**Solution:**
1. Check Codeium extension is enabled
2. Disable ad-blockers/privacy extensions in VS Code
3. Restart VS Code
4. Restart Codeium service: `brew services restart codeium`

---

## Next Steps for Learning

### Week 1: Setup & Basics
- [ ] Complete Docker Desktop setup
- [ ] Run MCP server successfully
- [ ] Explore available tools
- [ ] Read README.md and config.ini

### Week 2: Tool Learning
- [ ] Learn about Nmap scanning
- [ ] Practice with Nikto
- [ ] Understand input validation

### Week 3: Integration
- [ ] Use Copilot to ask questions about tools
- [ ] Use Codeium for code completions
- [ ] Create custom scanning functions

### Week 4: Advanced
- [ ] Add new security tools
- [ ] Implement logging and monitoring
- [ ] Create advanced reports

---

## Security Reminders

⚠️ **Before Testing Any Target:**
1. Confirm you have written permission
2. Understand applicable laws in your jurisdiction
3. Document all testing activities
4. Only scan networks in ALLOWED_NETWORKS
5. Start with safe, non-aggressive scans

✅ **Best Practices:**
- Always test in isolated lab environments first
- Keep detailed logs of all activities
- Stay updated on tool documentation
- Join security communities for knowledge sharing
- Take formal certifications (CEH, OSCP, etc.)

---

## Useful Resources

### Educational Platforms
- HackTheBox: https://www.hackthebox.com
- TryHackMe: https://tryhackme.com
- PentesterLab: https://pentesterlab.com

### Tool Documentation
- Nmap: https://nmap.org/book/
- OWASP: https://owasp.org
- CyberDefenders: https://cyberdefenders.org

### Community
- GitHub Security: https://github.com/security
- OWASP Community: https://owasp.org/
- Security StackExchange: https://security.stackexchange.com

---

## Support

If you encounter issues:

1. **Check logs first:**
   ```bash
   docker-compose logs -f
   ```

2. **Check Docker Desktop status:**
   - Make sure Docker is running
   - Check system resources

3. **Review configuration:**
   - Verify .env file settings
   - Check docker-compose.yml
   - Review Dockerfile

4. **Search for solutions:**
   - GitHub Issues in this repo
   - Docker documentation
   - Stack Overflow

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `docker-compose up -d` | Start the server |
| `docker-compose down` | Stop the server |
| `docker-compose logs -f` | View live logs |
| `docker-compose ps` | Show container status |
| `docker exec -it security-mcp-server bash` | Enter container shell |
| `docker-compose restart` | Restart container |
| `docker-compose build --no-cache` | Rebuild image |

---

**Happy Learning! 🚀**

Remember: With great power comes great responsibility. Always use these tools ethically and legally.
