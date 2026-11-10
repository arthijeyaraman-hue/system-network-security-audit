# Listening Port Audit

## Objective
Identify TCP services listening for incoming connections.

## Command Used
lsof -nP -iTCP -sTCP:LISTEN

## Observations
- Six listening entries were returned.
- Inspection was performed without administrator privileges.
- Some system-level information may not be visible to a normal user.
- A nullfs filesystem inspection warning was reported.

## Security Considerations
- Listening services should be identified and justified.
- Unnecessary network services may increase attack surface.
- Listening status alone does not establish that a service is exposed externally.
- Permission limitations should be considered when interpreting results.

## Environment
macOS - Personal learning environment

## Status
Initial listening-port inspection completed.

## Port Investigation

### Port 7000
- Associated process: Control Center
- Protocol: TCP
- State: LISTEN
- Initial identification completed.
- Further exposure analysis required.

### Port 49699
- Port-specific inspection attempted.
- lsof returned an incomplete-information warning.
- nullfs filesystem inspection warning observed.
- Process ownership could not be confirmed.

## Security Assessment
- No malicious activity established.
- Process identification is necessary before assessing risk.
- Listening status alone does not establish external accessibility.
- Further investigation may require elevated permissions.

## Established TCP Connection Analysis

Command:
lsof -nP -iTCP -sTCP:ESTABLISHED

Observation:
- 22 established TCP connection entries were observed.
- Connections were inspected using normal-user permissions.
- Raw IP addresses and personal identifiers were excluded.

Security Analysis:
- Established connections indicate active TCP sessions.
- Connection count alone cannot establish malicious activity.
- Process ownership and remote endpoints should be investigated.

Status:
Initial connection inspection completed.

### Established TCP Connection Review

- Command used: lsof -nP -iTCP -sTCP:ESTABLISHED
- Established TCP connection entries observed: 22
- Multiple application names were repeated.
- Observed system process names included rapportd and identitys.
- No raw IP addresses or sensitive identifiers were included.
- Process names and connection counts alone are insufficient to determine malicious activity.

### Process Verification

- rapportd: Executable located under /usr/libexec/.
- identitys: Two running instances observed under /System/.
- Code-signing checks showed Apple signing authorities.
- Findings are consistent with legitimate macOS system components.
- No processes were terminated or modified.

### Firewall Inspection

- Tool: macOS Application Firewall
- Command: socketfilterfw --getglobalstate
- Observed status: Disabled
- Assessment: Application Firewall was not enabled at the time of inspection.
- No firewall settings were modified.
- Further review is recommended before changing security settings.

### Stealth Mode Inspection

- Command: socketfilterfw --getstealthmode
- Observed status: Disabled
- Assessment: Stealth Mode was not enabled during inspection.
- No firewall settings were modified.

### Application Firewall Rules Inspection

- Command: socketfilterfw --listapps
- Application entries listed: 8
- Firewall status during inspection: Disabled
- Configured entries were observed but were not actively enforced by the disabled firewall.
- No application rules were modified.

###New Firewall Configuration Audit

Firewall Configuration Audit

Inspection Environment: macOS

Checks performed:

Configuration

Observed Result

Application Firewall

Disabled

Stealth Mode

Disabled

Block All Incoming Connections

Disabled

Configured Application Entries

8

Assessment:

The macOS Application Firewall was disabled during inspection.

Stealth Mode was not enabled.

Block All Incoming Connections was not enabled.

Eight application entries were present in the firewall configuration.

No firewall settings or application rules were modified.

Security Recommendation:

Review the firewall configuration and consider enabling the macOS Application Firewall.

Review application-specific incoming connection permissions.

Investigate other network filtering mechanisms separately.

Audit Limitation:
This inspection covered basic macOS Application Firewall settings. It did not establish whether other firewall mechanisms were active or whether any services were externally reachable.
