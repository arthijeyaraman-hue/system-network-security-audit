# System & Network Security Audit
## Project Overview

- A hands-on cybersecurity project focused on inspecting macOS system configurations, processes, network activity, and security controls. The project combines command-line auditing with Python automation to collect information, identify basic security concerns, and document findings.

## Environment

- Operating System: macOS

- Environment Type: Personal learning environment

- Language: Python 3

## Tools and Technologies

- macOS Terminal

- Python 3 and subprocess

- Git and GitHub

- uname, sw_vers, sysctl, df

- ps, ifconfig, lsof

- csrutil, spctl

- macOS Application Firewall utilities

## Audit Areas

- System and hardware identification

- Process inspection

- Network interfaces and connectivity

- Listening ports and TCP connections

- User accounts and permissions

- macOS security controls

## Key Activities and Findings

- Collected operating system, hardware, memory, and storage information.

- Inspected running processes and network interfaces.

- Examined listening ports and established TCP connections.

- Reviewed user permissions and account configuration.

- Checked macOS Application Firewall, FileVault, System Integrity Protection (SIP), and Gatekeeper.

- Identified that the Application Firewall was disabled and FileVault was off.

- Verified that SIP and Gatekeeper assessments were enabled.

- Practised sanitising audit documentation to avoid exposing identifying system information.

## Python Security Audit Automation

- Developed a Python script to automate basic macOS security checks and generate a text-based audit report.

## Features

- Collects operating system and Python version information.

- Checks macOS Application Firewall status.

- Checks System Integrity Protection (SIP).

- Checks Gatekeeper assessment status.

- Generates basic security findings and recommendations.

- Saves results to a text report.

## Concepts Demonstrated

- Python scripting and automation

- Subprocess execution

- Read-only system inspection

- Basic security analysis

- Report generation

## Security and Privacy

- Used read-only commands for the documented audit activities.

- Excluded personal identifying system information from published documentation.

- Kept generated audit reports out of version control.

## Project Limitations

- This is a basic educational audit, not a comprehensive security assessment.

- Some inspection commands may return incomplete results without administrator privileges.

- Listening ports alone do not establish whether a service is accessible over the internet.

- The audit does not verify every possible security control or vulnerability.

## Future Improvements

- Perform equivalent security checks in a Linux environment.

- Expand Python automation to include additional security checks.

- Improve automated risk classification and reporting.

-Add further network and system security analysis.

## Disclaimer

- Educational project conducted in a personal macOS environment. Findings represent observations at the time of the audit and should not be interpreted as a certification of system security.
