User Accounts and Permissions Audit

1. Account Privilege Inspection

Objective: Determine whether the current user account has administrative privileges.

Command:

dsmemberutil checkmembership -U "$(whoami)" -G admin

Observation:

Current account is not a member of the admin group.

Account classification: Standard (non-administrator) user.

No account permissions were modified.

2. Security Relevance

This configuration demonstrates separation between standard-user and administrative privileges.

The Principle of Least Privilege (PoLP) recommends granting users only the permissions necessary to perform their tasks.

3. Audit Status

Initial account privilege inspection completed. Additional group membership and permission checks pending.
 
## 2. Home Directory Permissions

**Command:** `ls -ld ~`

**Observed permissions:** `drwxr-x---`

- Owner: Read, write and execute permissions.
- Group: Read and execute permissions.
- Others: No permissions.

**Security observation:**
The home directory restricts access by other users, while allowing members of its assigned group to read and traverse it.

## 3. SSH Configuration Directory Inspection

**Command:** `ls -ld ~/.ssh`

**Observation:**
- SSH configuration directory was not found in the current user's home directory.
- No SSH directory permissions could be assessed.
- This does not establish whether the SSH service is enabled.
- No files or configurations were created or modified.

## 4. Remote Login Configuration Inspection

**Command:** `sudo systemsetup -getremotelogin`

**Observation:**
- Administrator authentication was required.
- Inspection was cancelled because administrator credentials were unavailable.
- Remote Login status could not be determined.
- No system settings were modified.

**Audit limitation:** Remote Login configuration requires elevated privileges to inspect.

## 5. Default Permission Mask (umask)

**Command:** `umask -S`

**Observed setting:** `u=rwx,g=rx,o=rx`
**Equivalent numeric umask:** `022`

**Typical resulting permissions:**
- Regular files: 644
- Directories: 755

**Security observation:**
The default umask allows group and other users to receive read permissions on newly created files and directories, subject to the permissions requested by the creating application.

## 6. Sudo Availability and Privilege Inspection

**Commands:**
- `which sudo`
- `sudo -l`

**Observations:**
- Sudo executable is available on the system.
- Sudo permission inspection required authentication.
- Inspection was cancelled before authentication.
- Effective sudo privileges remain unverified.
- No administrative commands were executed.

## 7. System Directory Permissions

**Inspection:** /etc and its target directory

- /etc: Symbolic link to /private/etc
- /private/etc: drwxr-xr-x (755)

**Security observation:**
- The system configuration directory is readable and accessible to users.
- Write access is restricted to the owner.
- Group and other users do not have directory write permission.

## 8. System Directory Permissions – /System

**Command:** `ls -ld /System`

**Observed permissions:** `drwxr-xr-x` (755)

**Security observation:**
- Owner has read, write and execute permissions.
- Group and other users have read and execute permissions.
- Group and other users do not have directory write permissions.
- macOS provides additional system protection mechanisms, including SIP.

9. System Integrity Protection (SIP)

Command: csrutil status

Observed status: Enabled

Security observation:

System Integrity Protection is active.

Critical macOS system resources receive additional protection against unauthorised modification.

SIP provides a security layer beyond conventional file permissions and administrator privileges.

No security settings were modified.

10. Gatekeeper Security Inspection

Command: spctl --status

Observed status: Assessments enabled

Security observation:

macOS Gatekeeper assessments are enabled.

Application security assessments help restrict execution of untrusted software.

This check confirms the assessment status but does not verify the security of every installed application.

No security settings were modified.

Command: fdesetup status

Observed status: FileVault is Off.

Security observation:

FileVault full-disk encryption is not enabled.

Stored data does not have FileVault's additional encryption protection.

Device loss or theft may present an increased data exposure risk.

No encryption settings were modified.

Recommendation:
Review enabling FileVault with the device administrator. Ensure recovery arrangements are understood before enabling encryption.

### Automatic Login

- Automatic Login: Configured for a user account
- Verification: Checked using macOS System Settings → Users & Groups
- Security observation: Automatic Login can allow access to the configured account at startup without manually entering its password at the login screen.
- No settings modified.
