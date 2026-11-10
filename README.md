# System & Network Security Audit

## Project Overview
A hands-on cybersecurity project focused on collecting
and analysing system and network information.

## Learning Objectives
- Understand operating system identification.
- Inspect hardware and storage information.
- Learn system and network inspection commands.
- Identify potentially sensitive system information.
- Apply data sanitisation before publishing audit reports.

## Tools and Commands
- Terminal
- uname
- sw_vers
- sysctl
- ps
- csrutil
- spctl
- lsof
- ifconfig
- df
- hostname

## Environment
- Operating System: macOS
- Environment Type: Personal learning environment
## Audit areas: 
 - System information, processes, network interfaces, listening ports, firewall, users and permissions.

## Initial Findings
- Identified operating system information.
- Inspected hardware and memory information.
- Examined filesystem capacity.
- Practised removing identifying information from reports.

## Security and Privacy
No personal identifiers, serial numbers, usernames,
private IP addresses, or raw system logs are included.

## Future Improvements
- Perform equivalent checks in a Linux environment.
- Inspect running processes and listening ports.
- Examine user accounts and permissions.
- Perform firewall checks.
- Develop a Python-based audit script.
- Generate an automated security report.

## Disclaimer
Educational project conducted on a personal system.

## Python Security Audit Automation

Developed a Python script to automate basic macOS security checks and generate a text-based audit report.

### Features
- Collects operating system and Python version information.
- Checks macOS Application Firewall status.
- Checks System Integrity Protection (SIP).
- Checks Gatekeeper assessment status.
- Automatically identifies security findings.
- Generates a report with findings and recommendations.

### Tools and Concepts
- Python 3
- subprocess module
- macOS command-line utilities
- Basic security auditing
- Automated reporting
