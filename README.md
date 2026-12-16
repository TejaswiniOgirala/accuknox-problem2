
# AccuKnox QA Trainee Assessment – Problem Statement 2

## Project Overview

This project implements two Python-based Linux administration and log analysis utilities.

Selected objectives:
1. System Health Monitoring Script
2. Apache/Nginx Log File Analyzer

Both utilities use Python's standard library. No external packages are required.

## Project Structure

```text
accuknox-problem2/
├── system_health.py
├── log_analyzer.py
├── access.log
└── README.md
```

## Objective 1: System Health Monitoring

### Features

- Monitors CPU usage using Linux `/proc/stat`.
- Monitors memory usage using `/proc/meminfo`.
- Monitors disk usage using Python `shutil`.
- Lists the top 10 running processes by CPU usage.
- Generates alerts when resource usage exceeds configured thresholds.

### Default Thresholds

| Resource | Threshold |
|---|---:|
| CPU | 80% |
| Memory | 80% |
| Disk | 80% |

### Execution

```bash
python3 system_health.py
```

### Testing

- CPU usage calculation verified.
- Memory usage calculation verified.
- Disk usage calculation verified.
- Running process listing verified.
- Alert mechanism tested successfully.
- Python syntax validation passed.

## Objective 2: Apache/Nginx Log File Analyzer

### Features

- Reads Apache/Nginx access logs.
- Counts total HTTP requests.
- Identifies HTTP 404 errors.
- Finds the most requested pages.
- Identifies top IP addresses by request count.
- Handles missing log files.

### Input File

The analyzer uses `access.log` as its default input file.

### Execution

```bash
python3 log_analyzer.py
```

### Sample Test Results

Tested using 10 sample Apache access log entries.

| Metric | Result |
|---|---:|
| Total requests | 10 |
| HTTP 404 errors | 2 |
| Most requested page | /index.html |
| Requests from top IP | 4 |

### Testing

- Log file reading verified.
- IP address extraction verified.
- Requested page extraction verified.
- HTTP status code extraction verified.
- Request counting verified.
- 404 error counting verified.
- Top pages and IP ranking verified.
- Python syntax validation passed.

## Requirements

- Ubuntu Linux or Ubuntu on WSL2.
- Python 3.10 or later.
- Standard Linux `ps` command.
- No third-party Python packages required.

## How to Run

Navigate to the project directory:

```bash
cd ~/accuknox-problem2
```

Run System Health Monitoring:

```bash
python3 system_health.py
```

Run Log File Analyzer:

```bash
python3 log_analyzer.py
```

Ensure `access.log` is present in the project directory before running the Log File Analyzer.

## Development Environment

- Operating System: Ubuntu on WSL2
- Programming Language: Python 3.14.4
- Editor: GNU Nano
- Libraries: Python Standard Library

## Conclusion

Both selected objectives have been implemented and tested successfully.

The scripts demonstrate Linux system resource monitoring, process inspection, log parsing, error detection, and automated reporting.

