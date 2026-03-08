"""Python log analyzer following PEP 8 standards."""

import re
from collections import Counter, defaultdict
from typing import List, Dict, Any


def create_simulated_log() -> List[str]:
    """Create simulated server log data."""
    return [
        "2024-01-15 10:23:45,123 - INFO - auth - User login successful",
        "2024-01-15 10:24:12,456 - ERROR - database - Connection timeout",
        "2024-01-15 10:24:15,789 - WARNING - auth - Failed login attempt",
        "2024-01-15 10:25:01,234 - INFO - api - Request processed",
        "2024-01-15 10:25:30,567 - ERROR - database - Query failed",
        "2024-01-15 10:26:12,890 - INFO - auth - User logout",
        "2024-01-15 10:26:45,123 - ERROR - api - Invalid request format",
        "2024-01-15 10:27:20,456 - WARNING - database - Slow query detected",
        "2024-01-15 10:28:05,789 - INFO - api - Request processed",
        "2024-01-15 10:28:35,012 - ERROR - auth - Authentication failed",
        "2024-01-15 10:29:10,345 - INFO - database - Connection established",
        "2024-01-15 10:29:40,678 - ERROR - api - Rate limit exceeded",
        "2024-01-15 10:30:15,901 - WARNING - auth - Session expired",
        "2024-01-15 10:30:45,234 - INFO - api - Request processed",
        "2024-01-15 10:31:20,567 - ERROR - database - Deadlock detected",
        "2024-01-15 10:31:50,890 - INFO - auth - User login successful",
        "2024-01-15 10:32:25,123 - ERROR - api - Internal server error",
        "2024-01-15 10:33:00,456 - WARNING - database - Memory usage high",
        "2024-01-15 10:33:30,789 - INFO - api - Request processed",
        "2024-01-15 10:34:05,012 - ERROR - auth - Token validation failed"
    ]


def parse_log_line(line: str) -> Dict[str, str]:
    """Parse a single log line into a dictionary."""
    pattern = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}) - (\w+) - (\w+) - (.*)'
    match = re.match(pattern, line)
    
    if match:
        return {
            'timestamp': match.group(1),
            'level': match.group(2),
            'module': match.group(3),
            'message': match.group(4)
        }
    return {}


def parse_logs(log_lines: List[str]) -> List[Dict[str, str]]:
    """Parse all log lines into a list of dictionaries."""
    return [parse_log_line(line) for line in log_lines if parse_log_line(line)]


def analyze_logs(parsed_logs: List[Dict[str, str]]) -> Dict[str, Any]:
    """Analyze parsed logs and generate summary statistics."""
    if not parsed_logs:
        return {}
    
    levels = Counter(log['level'] for log in parsed_logs)
    modules = Counter(log['module'] for log in parsed_logs)
    error_messages = Counter(
        log['message'] for log in parsed_logs if log['level'] == 'ERROR'
    )
    
    errors_by_module = defaultdict(list)
    for log in parsed_logs:
        if log['level'] == 'ERROR':
            errors_by_module[log['module']].append(log['message'])
    
    total_entries = len(parsed_logs)
    error_count = levels.get('ERROR', 0)
    error_rate = (error_count / total_entries) * 100 if total_entries > 0 else 0
    
    top_errors = error_messages.most_common(3)
    busiest_module = modules.most_common(1)[0] if modules else (None, 0)
    
    return {
        'total_entries': total_entries,
        'error_rate': round(error_rate, 2),
        'top_errors': top_errors,
        'busiest_module': busiest_module[0] if busiest_module[0] else None,
        'level_distribution': dict(levels),
        'module_activity': dict(modules),
        'errors_by_module': dict(errors_by_module)
    }


def main() -> None:
    """Main function to demonstrate log analysis."""
    log_data = create_simulated_log()
    parsed_logs = parse_logs(log_data)
    analysis = analyze_logs(parsed_logs)
    
    print("Log Analysis Summary:")
    print(f"Total entries: {analysis['total_entries']}")
    print(f"Error rate: {analysis['error_rate']}%")
    print(f"\nTop error messages:")
    for error, count in analysis['top_errors']:
        print(f"  {error}: {count}")
    print(f"\nBusiest module: {analysis['busiest_module']}")
    print(f"\nLog level distribution:")
    for level, count in analysis['level_distribution'].items():
        print(f"  {level}: {count}")
    print(f"\nModule activity:")
    for module, count in analysis['module_activity'].items():
        print(f"  {module}: {count}")


if __name__ == "__main__":
    main()
