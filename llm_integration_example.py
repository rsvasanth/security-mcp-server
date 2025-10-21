#!/usr/bin/env python3
"""
Example: Integrating Security MCP Server with LLMs
This shows how to use the MCP server with Claude or other LLMs
"""

import json
from typing import Dict, Any, List
import asyncio

# Example using hypothetical MCP client library
# In production, use the actual MCP client for your LLM

class SecurityAssistant:
    """
    Security testing assistant that uses MCP server
    for controlled penetration testing
    """
    
    def __init__(self, mcp_server_url: str = "http://localhost:5000"):
        self.mcp_url = mcp_server_url
        self.scan_history = []
        
    async def analyze_target(self, target: str, comprehensive: bool = False):
        """
        Perform security analysis on a target
        
        Args:
            target: IP address or hostname to analyze
            comprehensive: Whether to run all available scans
        
        Returns:
            Security assessment report
        """
        print(f"\n🔍 Starting security analysis of {target}")
        print("=" * 60)
        
        report = {
            "target": target,
            "timestamp": "2024-01-01 00:00:00",
            "findings": [],
            "risk_level": "unknown",
            "recommendations": []
        }
        
        # Step 1: Network reconnaissance
        print("\n📡 Phase 1: Network Reconnaissance")
        nmap_result = await self.run_nmap_scan(target)
        report["findings"].append(nmap_result)
        
        # Step 2: Web vulnerability scanning (if web services found)
        if self.has_web_services(nmap_result):
            print("\n🌐 Phase 2: Web Vulnerability Scanning")
            
            # Run Nikto
            nikto_result = await self.run_nikto_scan(target)
            report["findings"].append(nikto_result)
            
            # Check for WordPress
            if await self.is_wordpress(target):
                print("  └─ WordPress detected, running WPScan...")
                wp_result = await self.run_wpscan(target)
                report["findings"].append(wp_result)
            
            # Directory enumeration
            if comprehensive:
                print("  └─ Running directory enumeration...")
                dirb_result = await self.run_dirb_scan(target)
                report["findings"].append(dirb_result)
        
        # Step 3: Generate recommendations
        report["recommendations"] = self.generate_recommendations(report["findings"])
        report["risk_level"] = self.assess_risk_level(report["findings"])
        
        return report
    
    async def run_nmap_scan(self, target: str) -> Dict:
        """Run network scan with nmap"""
        print(f"  └─ Scanning ports and services on {target}...")
        
        # Simulated MCP call
        result = {
            "tool": "nmap",
            "open_ports": [22, 80, 443, 3306],
            "services": {
                "22": "SSH (OpenSSH 8.2)",
                "80": "HTTP (Apache 2.4.41)",
                "443": "HTTPS (Apache 2.4.41)",
                "3306": "MySQL 5.7.32"
            },
            "os_guess": "Linux 4.15 - 5.6"
        }
        
        print(f"      ✓ Found {len(result['open_ports'])} open ports")
        return result
    
    async def run_nikto_scan(self, target: str) -> Dict:
        """Run web vulnerability scan with Nikto"""
        print(f"  └─ Scanning web vulnerabilities on {target}...")
        
        # Simulated MCP call
        result = {
            "tool": "nikto",
            "vulnerabilities": [
                {"severity": "medium", "description": "Server leaks version information"},
                {"severity": "low", "description": "Missing X-Frame-Options header"},
                {"severity": "medium", "description": "Directory indexing found"}
            ],
            "interesting_files": ["/admin/", "/backup/", "/.git/"]
        }
        
        print(f"      ✓ Found {len(result['vulnerabilities'])} potential issues")
        return result
    
    async def is_wordpress(self, target: str) -> bool:
        """Check if target is running WordPress"""
        # Simulated check - in reality, would check for WP signatures
        return True  # For demo purposes
    
    async def run_wpscan(self, target: str) -> Dict:
        """Run WordPress vulnerability scan"""
        result = {
            "tool": "wpscan",
            "wordpress_version": "5.8.1",
            "vulnerable_plugins": [
                {"name": "contact-form-7", "version": "5.4", "vulnerabilities": 2}
            ],
            "users_found": ["admin", "editor"]
        }
        return result
    
    async def run_dirb_scan(self, target: str) -> Dict:
        """Run directory enumeration"""
        result = {
            "tool": "dirb",
            "directories_found": [
                "/admin/", "/uploads/", "/includes/", "/config/"
            ],
            "interesting_files": ["config.php.bak", "database.sql"]
        }
        return result
    
    def has_web_services(self, nmap_result: Dict) -> bool:
        """Check if target has web services"""
        web_ports = [80, 443, 8080, 8443]
        if "open_ports" in nmap_result:
            return any(port in nmap_result["open_ports"] for port in web_ports)
        return False
    
    def assess_risk_level(self, findings: List[Dict]) -> str:
        """Assess overall risk level based on findings"""
        # Simplified risk assessment logic
        high_risk_indicators = 0
        medium_risk_indicators = 0
        
        for finding in findings:
            if "vulnerabilities" in finding:
                for vuln in finding["vulnerabilities"]:
                    if vuln.get("severity") == "high":
                        high_risk_indicators += 1
                    elif vuln.get("severity") == "medium":
                        medium_risk_indicators += 1
        
        if high_risk_indicators > 0:
            return "HIGH"
        elif medium_risk_indicators > 2:
            return "MEDIUM"
        else:
            return "LOW"
    
    def generate_recommendations(self, findings: List[Dict]) -> List[str]:
        """Generate security recommendations based on findings"""
        recommendations = []
        
        for finding in findings:
            if finding.get("tool") == "nmap":
                if 3306 in finding.get("open_ports", []):
                    recommendations.append("MySQL port (3306) is exposed. Consider restricting access.")
                if 22 in finding.get("open_ports", []):
                    recommendations.append("Ensure SSH (port 22) uses key-based authentication.")
            
            elif finding.get("tool") == "nikto":
                if any(v["severity"] == "high" for v in finding.get("vulnerabilities", [])):
                    recommendations.append("Address high-severity vulnerabilities immediately.")
                if "/.git/" in finding.get("interesting_files", []):
                    recommendations.append("Remove .git directory from web root.")
            
            elif finding.get("tool") == "wpscan":
                if finding.get("vulnerable_plugins"):
                    recommendations.append("Update or remove vulnerable WordPress plugins.")
                if "admin" in finding.get("users_found", []):
                    recommendations.append("Change default 'admin' username.")
        
        return recommendations if recommendations else ["No critical issues found. Maintain regular security updates."]
    
    def generate_report(self, analysis: Dict) -> str:
        """Generate human-readable security report"""
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║                 SECURITY ASSESSMENT REPORT                   ║
╚══════════════════════════════════════════════════════════════╝

Target: {analysis['target']}
Date: {analysis['timestamp']}
Risk Level: {analysis['risk_level']}

═══════════════════════════════════════════════════════════════
FINDINGS SUMMARY
═══════════════════════════════════════════════════════════════
"""
        
        for finding in analysis['findings']:
            tool = finding.get('tool', 'unknown')
            report += f"\n{tool.upper()} Results:\n"
            
            if tool == "nmap":
                report += f"  • Open Ports: {', '.join(map(str, finding.get('open_ports', [])))}\n"
                report += f"  • OS Detection: {finding.get('os_guess', 'Unknown')}\n"
            
            elif tool == "nikto":
                vulns = finding.get('vulnerabilities', [])
                report += f"  • Vulnerabilities Found: {len(vulns)}\n"
                for vuln in vulns[:3]:  # Show top 3
                    report += f"    - [{vuln['severity'].upper()}] {vuln['description']}\n"
            
            elif tool == "wpscan":
                report += f"  • WordPress Version: {finding.get('wordpress_version', 'Unknown')}\n"
                report += f"  • Vulnerable Plugins: {len(finding.get('vulnerable_plugins', []))}\n"
        
        report += """
═══════════════════════════════════════════════════════════════
RECOMMENDATIONS
═══════════════════════════════════════════════════════════════
"""
        for i, rec in enumerate(analysis['recommendations'], 1):
            report += f"{i}. {rec}\n"
        
        report += """
═══════════════════════════════════════════════════════════════
DISCLAIMER
═══════════════════════════════════════════════════════════════
This report is for authorized security testing only. Ensure you
have permission to test the target system before taking action.
"""
        return report


async def main():
    """Example usage of the Security Assistant"""
    
    print("\n🔒 LLM-POWERED SECURITY TESTING ASSISTANT 🔒")
    print("=" * 60)
    print("This demonstrates how to integrate the MCP server with LLMs")
    print("for intelligent security testing and analysis.\n")
    
    # Initialize the assistant
    assistant = SecurityAssistant()
    
    # Example: Analyze a target
    target = "192.168.1.100"  # Example target in allowed network
    
    print(f"Starting analysis of {target}")
    print("NOTE: This is a simulated demonstration\n")
    
    # Run comprehensive analysis
    analysis = await assistant.analyze_target(target, comprehensive=True)
    
    # Generate and print report
    report = assistant.generate_report(analysis)
    print(report)
    
    # Example prompt for LLM integration
    llm_prompt = f"""
Based on the security scan results, please provide:
1. A risk assessment summary
2. Prioritized remediation steps
3. Estimated time and effort for fixes

Scan Results:
{json.dumps(analysis, indent=2)}
"""
    
    print("\n" + "=" * 60)
    print("LLM INTEGRATION EXAMPLE")
    print("=" * 60)
    print("\nPrompt that would be sent to Claude or another LLM:")
    print("-" * 60)
    print(llm_prompt[:500] + "...")  # Show partial prompt
    
    print("\n" + "=" * 60)
    print("✅ Demo completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
