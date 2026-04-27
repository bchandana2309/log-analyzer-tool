from collections import Counter
from datetime import datetime
import sys
import os

def parse_logs(log_file):
    """Read log file and extract errors"""
    errors = []
    
    if not os.path.exists(log_file):
        print(f"Error: File {log_file} not found!")
        sys.exit(1)
    
    with open(log_file, 'r') as f:
        for line in f:
            if 'ERROR' in line:
                error_msg = line.split('ERROR: ')[1].strip()
                errors.append(error_msg)
    
    return errors

def analyze_errors(errors):
    """Analyze and count errors"""
    if not errors:
        print("No errors found in log file!")
        return
    
    counts = Counter(errors)
    
    print("=" * 50)
    print("LOG ANALYSIS REPORT")
    print("=" * 50)
    print(f"Total errors found: {len(errors)}")
    print()
    
    # Most repeated error
    most_repeated = counts.most_common(1)[0]
    print(f"Most repeated error:")
    print(f"  → {most_repeated[0]}")
    print(f"  → Occurred {most_repeated[1]} times")
    print()
    
    # Top 3 errors
    print("Top 3 errors:")
    for i, (error, count) in enumerate(counts.most_common(3), 1):
        print(f"  {i}. {error} — {count} times")
    print("=" * 50)

def filter_by_time(log_file, start_time, end_time):
    """Find errors within a time range"""
    errors = []
    
    with open(log_file, 'r') as f:
        for line in f:
            if 'ERROR' in line:
                try:
                    timestamp_str = line.split('[')[1].split(']')[0]
                    timestamp = datetime.strptime(
                        timestamp_str, '%Y-%m-%d %H:%M:%S')
                    
                    if start_time <= timestamp <= end_time:
                        error_msg = line.split('ERROR: ')[1].strip()
                        errors.append(error_msg)
                except:
                    continue
    
    return errors

if __name__ == "__main__":
    log_file = sys.argv[1] if len(sys.argv) > 1 else "sample.log"
    errors = parse_logs(log_file)
    analyze_errors(errors)