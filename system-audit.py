import platform
import datetime
import subprocess

# Collect system information
os_name = platform.system()
os_version = platform.mac_ver()[0]
python_version = platform.python_version()
audit_time = datetime.datetime.now()

# Function to run read-only security checks
def run_check(name, command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout.strip() or result.stderr.strip()

        if not output:
            output = f"Command returned exit code {result.returncode}"

        return f"{name}: {output}"

    except Exception as error:
        return f"{name}: Check unavailable ({type(error).__name__})"


# Run security checks
firewall = run_check(
    "Application Firewall",
    ["/usr/libexec/ApplicationFirewall/socketfilterfw",
     "--getglobalstate"]
)

sip = run_check(
    "System Integrity Protection",
    ["csrutil", "status"]
)

gatekeeper = run_check(
    "Gatekeeper",
    ["spctl", "--status"]
)
# Analyse security findings
findings = []

if "disabled" in firewall.lower():
    findings.append(
        "WARNING: Application Firewall is disabled. "
        "Review enabling it with an administrator."
    )
else:
    findings.append(
        "Application Firewall status should be reviewed."
    )
if "enabled" in sip.lower():
    findings.append(
        "System Integrity Protection is enabled."
    )
else:
    findings.append(
        "WARNING: System Integrity Protection may be disabled. "
        "Review system security settings."
    )
if "assessments enabled" in gatekeeper.lower():
    findings.append(
        "Gatekeeper assessments are enabled."
    )
else:
    findings.append(
        "WARNING: Gatekeeper assessments may be disabled. "
        "Review application security settings."
    )

# Create report
report = f"""
SYSTEM SECURITY AUDIT
--------------------
Operating System: {os_name}
OS Version: {os_version}
Python Version: {python_version}
Audit Date and Time: {audit_time}

SECURITY CHECKS
---------------
{firewall}
{sip}
{gatekeeper}
SECURITY FINDINGS
-----------------
{chr(10).join(findings)}
Audit completed.
"""

# Save report
with open("python-audit-report.txt", "w") as file:
    file.write(report)

print("Security audit completed.")
print("Report saved as python-audit-report.txt")