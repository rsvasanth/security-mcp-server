#!/usr/bin/env python3
"""
Security Tools MCP Server
Educational penetration testing tools server for authorized testing only.
"""

import os
import re
import subprocess
import json
from typing import Dict, List, Optional, Any
from fastmcp import FastMCP
import logging
from ipaddress import ip_address, ip_network
import validators

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("security-tools-mcp")

# Configuration from environment variables
ALLOWED_NETWORKS = os.getenv("ALLOWED_NETWORKS", "10.0.0.0/8,172.16.0.0/12,192.168.0.0/16").split(",")
MAX_TIMEOUT = int(os.getenv("MAX_TIMEOUT", "300"))
ENABLE_AGGRESSIVE = os.getenv("ENABLE_AGGRESSIVE", "false").lower() == "true"

def sanitize_input(input_str: str, allowed_pattern: str = r'^[\w\.\-\:\/\=\,\s]+$') -> str:
    """Sanitize user input to prevent command injection"""
    if not input_str:
        return ""
    
    # Remove any shell metacharacters
    sanitized = re.sub(r'[;&|`$<>\\"\'\n\r]', '', input_str)
    
    # Validate against allowed pattern
    if not re.match(allowed_pattern, sanitized):
        raise ValueError(f"Invalid input format: {input_str}")
    
    return sanitized

def validate_target(target: str) -> bool:
    """Validate that target is in allowed networks"""
    try:
        # Check if it's a valid IP
        if validators.ipv4(target) or validators.ipv6(target):
            target_ip = ip_address(target)
            for network_str in ALLOWED_NETWORKS:
                if target_ip in ip_network(network_str.strip()):
                    return True
        # Check if it's a valid domain/hostname
        elif validators.domain(target) or validators.url(target):
            # For domains, we'll allow them but log a warning
            logger.warning(f"Testing domain/URL: {target} - ensure you have permission")
            return True
        return False
    except Exception as e:
        logger.error(f"Target validation error: {e}")
        return False

def run_command(cmd: List[str], timeout: int = MAX_TIMEOUT) -> Dict[str, Any]:
    """Execute a command safely and return results"""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": f"Command timed out after {timeout} seconds"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@mcp.tool()
def nmap_scan(
    target: str,
    scan_type: str = "basic",
    ports: Optional[str] = None,
    additional_flags: Optional[str] = None
) -> Dict[str, Any]:
    """
    Perform network scanning with nmap
    
    Args:
        target: IP address, hostname, or network range to scan
        scan_type: Type of scan (basic, stealth, version, script, aggressive)
        ports: Specific ports to scan (e.g., "80,443" or "1-1000")
        additional_flags: Additional nmap flags (sanitized)
    
    Returns:
        Scan results and discovered information
    """
    if not validate_target(target):
        return {"error": "Target not in allowed networks or invalid format"}
    
    target = sanitize_input(target)
    
    # Build nmap command based on scan type
    cmd = ["nmap"]
    
    scan_types = {
        "basic": ["-sV"],
        "stealth": ["-sS", "-sV"],
        "version": ["-sV", "-O"],
        "script": ["-sC", "-sV"],
        "aggressive": ["-A"] if ENABLE_AGGRESSIVE else ["-sV", "-sC"]
    }
    
    cmd.extend(scan_types.get(scan_type, ["-sV"]))
    
    if ports:
        ports = sanitize_input(ports, r'^[\d\-\,]+$')
        cmd.extend(["-p", ports])
    
    if additional_flags:
        # Only allow specific safe flags
        safe_flags = {
            "--open": "--open",
            "-Pn": "-Pn",
            "-n": "-n",
            "--reason": "--reason"
        }
        for flag in additional_flags.split():
            if flag in safe_flags:
                cmd.append(safe_flags[flag])
    
    cmd.append(target)
    
    logger.info(f"Running nmap scan: {' '.join(cmd)}")
    result = run_command(cmd)
    
    return {
        "command": " ".join(cmd),
        "target": target,
        "scan_type": scan_type,
        "result": result
    }

@mcp.tool()
def nikto_scan(
    target: str,
    port: int = 80,
    ssl: bool = False,
    tuning: Optional[str] = None
) -> Dict[str, Any]:
    """
    Perform web server scanning with Nikto
    
    Args:
        target: Web server hostname or IP
        port: Port to scan
        ssl: Use SSL/HTTPS
        tuning: Tuning options (1-9, x)
    
    Returns:
        Web vulnerability scan results
    """
    if not validate_target(target):
        return {"error": "Target not in allowed networks or invalid format"}
    
    target = sanitize_input(target)
    
    cmd = ["nikto", "-h", target, "-port", str(port)]
    
    if ssl:
        cmd.append("-ssl")
    
    if tuning:
        tuning = sanitize_input(tuning, r'^[1-9x]+$')
        cmd.extend(["-Tuning", tuning])
    
    # Add output format
    cmd.extend(["-Format", "txt"])
    
    logger.info(f"Running Nikto scan: {' '.join(cmd)}")
    result = run_command(cmd, timeout=600)  # Nikto can take longer
    
    return {
        "command": " ".join(cmd),
        "target": target,
        "port": port,
        "ssl": ssl,
        "result": result
    }

@mcp.tool()
def sqlmap_scan(
    target_url: str,
    cookie: Optional[str] = None,
    data: Optional[str] = None,
    level: int = 1,
    risk: int = 1
) -> Dict[str, Any]:
    """
    Test for SQL injection vulnerabilities with sqlmap
    
    Args:
        target_url: URL to test for SQL injection
        cookie: Cookie string for authenticated scanning
        data: POST data to test
        level: Test level (1-5, higher is more thorough)
        risk: Risk level (1-3, higher allows more dangerous tests)
    
    Returns:
        SQL injection test results
    """
    if not validate_target(target_url.split('/')[2].split(':')[0]):
        return {"error": "Target not in allowed networks or invalid format"}
    
    target_url = sanitize_input(target_url, r'^https?://[\w\.\-\:\/\?\=\&]+$')
    
    cmd = ["sqlmap", "-u", target_url, "--batch"]  # --batch for non-interactive
    
    # Limit level and risk for safety
    level = min(max(level, 1), 3)
    risk = min(max(risk, 1), 2)
    
    cmd.extend(["--level", str(level), "--risk", str(risk)])
    
    if cookie:
        cookie = sanitize_input(cookie)
        cmd.extend(["--cookie", cookie])
    
    if data:
        data = sanitize_input(data)
        cmd.extend(["--data", data])
    
    # Add some safety flags
    cmd.extend(["--random-agent", "--timeout=30"])
    
    logger.info(f"Running sqlmap scan: {' '.join(cmd)}")
    result = run_command(cmd)
    
    return {
        "command": " ".join(cmd),
        "target_url": target_url,
        "level": level,
        "risk": risk,
        "result": result
    }

@mcp.tool()
def wpscan_scan(
    target_url: str,
    enumerate: Optional[str] = "vp",
    api_token: Optional[str] = None
) -> Dict[str, Any]:
    """
    Scan WordPress sites for vulnerabilities
    
    Args:
        target_url: WordPress site URL
        enumerate: What to enumerate (u=users, p=plugins, t=themes, v=vulnerable)
        api_token: WPScan API token for vulnerability data
    
    Returns:
        WordPress vulnerability scan results
    """
    if not validate_target(target_url.split('/')[2].split(':')[0]):
        return {"error": "Target not in allowed networks or invalid format"}
    
    target_url = sanitize_input(target_url, r'^https?://[\w\.\-\:\/]+$')
    
    cmd = ["wpscan", "--url", target_url, "--no-update"]
    
    if enumerate:
        enumerate = sanitize_input(enumerate, r'^[uptv]+$')
        cmd.extend(["-e", enumerate])
    
    if api_token:
        api_token = sanitize_input(api_token, r'^[\w\-]+$')
        cmd.extend(["--api-token", api_token])
    
    # Add safety flags
    cmd.extend(["--random-user-agent"])
    
    logger.info(f"Running WPScan: {' '.join(cmd)}")
    result = run_command(cmd)
    
    return {
        "command": " ".join(cmd),
        "target_url": target_url,
        "enumerate": enumerate,
        "result": result
    }

@mcp.tool()
def dirb_scan(
    target_url: str,
    wordlist: str = "common",
    extensions: Optional[str] = None,
    recursive: bool = False
) -> Dict[str, Any]:
    """
    Directory and file enumeration with dirb
    
    Args:
        target_url: Target URL to scan
        wordlist: Wordlist to use (common, small, big)
        extensions: File extensions to search for
        recursive: Enable recursive scanning
    
    Returns:
        Discovered directories and files
    """
    if not validate_target(target_url.split('/')[2].split(':')[0]):
        return {"error": "Target not in allowed networks or invalid format"}
    
    target_url = sanitize_input(target_url, r'^https?://[\w\.\-\:\/]+$')
    
    # Map wordlist names to paths
    wordlists = {
        "common": "/usr/share/dirb/wordlists/common.txt",
        "small": "/usr/share/dirb/wordlists/small.txt",
        "big": "/usr/share/dirb/wordlists/big.txt"
    }
    
    wordlist_path = wordlists.get(wordlist, wordlists["common"])
    
    cmd = ["dirb", target_url, wordlist_path]
    
    if extensions:
        extensions = sanitize_input(extensions, r'^[\w\,\.]+$')
        cmd.extend(["-X", extensions])
    
    if not recursive:  # dirb is recursive by default
        cmd.append("-r")
    
    # Add safety flags
    cmd.extend(["-w"])  # Don't stop on warning messages
    
    logger.info(f"Running dirb scan: {' '.join(cmd)}")
    result = run_command(cmd)
    
    return {
        "command": " ".join(cmd),
        "target_url": target_url,
        "wordlist": wordlist,
        "result": result
    }

@mcp.tool()
def searchsploit_search(
    search_terms: str,
    exclude: Optional[str] = None,
    json_output: bool = False
) -> Dict[str, Any]:
    """
    Search for exploits in exploit database
    
    Args:
        search_terms: Terms to search for
        exclude: Terms to exclude from results
        json_output: Return results in JSON format
    
    Returns:
        Matching exploits and references
    """
    search_terms = sanitize_input(search_terms, r'^[\w\s\.\-]+$')
    
    cmd = ["searchsploit"]
    
    if exclude:
        exclude = sanitize_input(exclude, r'^[\w\s\.\-]+$')
        cmd.extend(["--exclude", exclude])
    
    if json_output:
        cmd.append("-j")
    
    # Add search terms
    cmd.extend(search_terms.split())
    
    logger.info(f"Running searchsploit: {' '.join(cmd)}")
    result = run_command(cmd)
    
    # Parse JSON output if requested
    if json_output and result.get("success"):
        try:
            result["parsed_json"] = json.loads(result["stdout"])
        except json.JSONDecodeError:
            result["parsed_json"] = None
    
    return {
        "command": " ".join(cmd),
        "search_terms": search_terms,
        "result": result
    }

@mcp.tool()
def get_server_info() -> Dict[str, Any]:
    """
    Get information about the MCP server configuration
    
    Returns:
        Server configuration and available tools
    """
    return {
        "server_name": "security-tools-mcp",
        "version": "1.0.0",
        "allowed_networks": ALLOWED_NETWORKS,
        "max_timeout": MAX_TIMEOUT,
        "aggressive_mode": ENABLE_AGGRESSIVE,
        "available_tools": [
            "nmap_scan",
            "nikto_scan",
            "sqlmap_scan",
            "wpscan_scan",
            "dirb_scan",
            "searchsploit_search"
        ],
        "warning": "This server is for authorized security testing only. Only test systems you own or have explicit permission to test."
    }

if __name__ == "__main__":
    mcp.run()
