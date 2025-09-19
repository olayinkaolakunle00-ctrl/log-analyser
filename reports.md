
---

## 📑 `report.md`
```markdown
# Cybersecurity Project Report
## Project Title: Log Analyzer

### Objective
To create a basic log analysis tool that scans system log files for suspicious entries, helping beginners learn how logs are used to detect security incidents.

### How It Works
- Reads a log file line by line.
- Searches for predefined suspicious keywords (like 'error', 'fail', 'unauthorized').
- Flags and prints matching lines with line numbers.

### Tools Used
- Python 3.x
- Regular expressions (`re` module)

### Use Case
- Teaching SOC basics and log analysis
- Identifying failed login attempts or errors in system logs

### Advantages
- Lightweight and easy to customize
- Helps visualize suspicious activity in logs
- Good starter project for SOC training

### Limitations
- Only detects known keywords
- May produce false positives
- Does not parse structured logs (JSON, CSV, etc.)

### Ethical Considerations
- Only use with permission on systems you are authorized to analyze.
- Do not use to collect or expose private log data without consent.

### Outcome
The project successfully detected suspicious entries in sample log files, demonstrating how log analysis helps in detecting and investigating security issues.
