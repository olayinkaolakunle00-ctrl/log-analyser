import re

# Keywords to look for (can be expanded)
SUSPICIOUS_KEYWORDS = ["error", "fail", "unauthorized", "denied", "invalid"]

def analyze_logs(log_file):
    try:
        with open(log_file, 'r', encoding='utf-8', errors='ignore') as file:
            lines = file.readlines()

        print(f"=== Analyzing {log_file} ===")
        for line_no, line in enumerate(lines, 1):
            for keyword in SUSPICIOUS_KEYWORDS:
                if re.search(keyword, line, re.IGNORECASE):
                    print(f"[!] Suspicious entry at line {line_no}: {line.strip()}")
                    break

    except FileNotFoundError:
        print("Log file not found.")

if __name__ == "__main__":
    print("=== Log Analyzer ===")
    path = input("Enter the path to the log file: ").strip()
    analyze_logs(path)
