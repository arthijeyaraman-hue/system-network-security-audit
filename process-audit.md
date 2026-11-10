# Process Audit

## Objective
Inspect running processes and observe their
resource utilisation.

## Command Used

ps -Ao pid,comm,%cpu,%mem | head -n 15

## Observations

- 14 process entries were displayed.
- Multiple system and application processes were observed.
- CPU utilisation appeared normal in the displayed sample.
- Memory utilisation appeared normal in the displayed sample.
- No process was terminated or modified.

## Security Considerations

- Unknown processes should be investigated.
- High resource utilisation may require further analysis.
- Process names alone are insufficient to establish whether
  a process is malicious.

## Environment
macOS - Personal learning environment

## Status
Initial process inspection completed.
