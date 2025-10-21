#!/usr/bin/env python3
"""
Test client for Security Tools MCP Server
This script tests the basic functionality of the MCP server
"""

import json
import sys
from typing import Dict, Any

# For demonstration purposes, using mock client
# In production, use actual MCP client library
class MockMCPClient:
    """Mock MCP client for testing"""
    
    def __init__(self, server_url: str):
        self.server_url = server_url
        print(f"Connecting to MCP server at {server_url}")
    
    def call(self, tool_name: str, params: Dict[str, Any] = None) -> Dict:
        """Simulate calling an MCP tool"""
        print(f"\n📡 Calling tool: {tool_name}")
        if params:
            print(f"   Parameters: {json.dumps(params, indent=2)}")
        
        # Simulate responses for testing
        if tool_name == "get_server_info":
            return {
                "server_name": "security-tools-mcp",
                "version": "1.0.0",
                "allowed_networks": ["10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"],
                "available_tools": [
                    "nmap_scan", "nikto_scan", "sqlmap_scan",
                    "wpscan_scan", "dirb_scan", "searchsploit_search"
                ]
            }
        else:
            return {"status": "simulated", "tool": tool_name, "params": params}

def run_tests():
    """Run test suite for MCP server"""
    
    print("=" * 60)
    print("SECURITY TOOLS MCP SERVER - TEST SUITE")
    print("=" * 60)
    print("\n⚠️  This is a test client for demonstration purposes")
    print("Replace MockMCPClient with actual MCP client in production\n")
    
    # Initialize client
    client = MockMCPClient("http://localhost:5000")
    
    # Test 1: Get server information
    print("\n✅ Test 1: Getting server information...")
    info = client.call("get_server_info")
    print(f"   Server: {info['server_name']} v{info['version']}")
    print(f"   Available tools: {', '.join(info['available_tools'])}")
    
    # Test 2: Nmap scan (simulated)
    print("\n✅ Test 2: Testing nmap scan...")
    nmap_result = client.call("nmap_scan", {
        "target": "192.168.1.1",
        "scan_type": "basic",
        "ports": "80,443"
    })
    print(f"   Result: {nmap_result['status']}")
    
    # Test 3: Nikto scan (simulated)
    print("\n✅ Test 3: Testing Nikto scan...")
    nikto_result = client.call("nikto_scan", {
        "target": "192.168.1.100",
        "port": 80,
        "ssl": False
    })
    print(f"   Result: {nikto_result['status']}")
    
    # Test 4: Directory enumeration (simulated)
    print("\n✅ Test 4: Testing directory enumeration...")
    dirb_result = client.call("dirb_scan", {
        "target_url": "http://192.168.1.100",
        "wordlist": "common"
    })
    print(f"   Result: {dirb_result['status']}")
    
    # Test 5: Exploit search (simulated)
    print("\n✅ Test 5: Testing exploit search...")
    exploit_result = client.call("searchsploit_search", {
        "search_terms": "apache 2.4",
        "json_output": True
    })
    print(f"   Result: {exploit_result['status']}")
    
    print("\n" + "=" * 60)
    print("✅ All tests completed successfully!")
    print("=" * 60)
    print("\n📝 Notes:")
    print("- This test client simulates MCP calls")
    print("- In production, replace with actual MCP client library")
    print("- Always test on authorized systems only")
    print("- Check logs in ./logs directory for actual server output")

def main():
    """Main function"""
    print("\n🔒 SECURITY TOOLS MCP SERVER TEST CLIENT 🔒\n")
    print("⚠️  WARNING: Only test on systems you own or have permission to test!\n")
    
    response = input("Do you want to run the test suite? (yes/no): ")
    if response.lower() != "yes":
        print("Test cancelled.")
        sys.exit(0)
    
    try:
        run_tests()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
