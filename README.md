# System Information Report Task

## Task Overview
This task requires creating a bash script that gathers system information and generates a formatted report.

## Requirements
- Create a bash script `system-report.sh` under `/app`  
- Make the script **executable** (`chmod +x system-report.sh`)  
- Script must generate a file `system-info.txt` with the required format  
- Script must **always overwrite** the report file with fresh system data  
- Running the script multiple times must produce **consistent output structure**  

## System Information to Collect
The following information must be gathered using **real system commands** (not hardcoded):
- Date and Time → `date`
- Hostname → `hostname`
- Kernel Version → `uname -r`
- Total Memory → `free -h`
- Disk Usage (root filesystem) → `df -h /`
- Current Directory → `pwd`
- Running Processes → `ps aux | wc -l`

SYSTEM INFORMATION REPORT

Date and Time: [current date/time from date]
Hostname: [system hostname from hostname]
Kernel Version: [kernel version from uname -r]
Total Memory: [total memory from free -h]
Disk Usage: [disk usage from df -h /]
Current Directory: [working directory from pwd]
Running Processes: [process count from ps aux | wc -l]


The script output must be **identical in structure** across runs (only dynamic values like date/time, hostname, etc. may change).

## Testing
The provided tests verify:
- Script file exists and is executable
- Report file is generated with correct format
- Each required field is present
- **Hostname matches the actual system hostname**
- **Kernel version matches the system output**
- **Date/time is retrieved from the system**
- Values are plausible (non-empty and realistic)
- Script uses the required Unix commands
- Report structure is consistent across multiple runs

## Solution Approach
The solution uses standard Unix tools with simple redirection (`>`, `>>`) to write to `system-info.txt`. The script is kept idempotent so repeated runs overwrite old data consistently.

## Running the Project

### 1. Build the Docker container

```bash
docker compose build
```

### 2. Generate the system information report

```bash
docker compose run web bash -c "/app/system-report.sh"
```

This will create the report at:

```
/app/system-info.txt
```

You can view the contents with:

```bash
docker compose run web cat /app/system-info.txt
```

### 3. Run all tests

```bash
docker compose run web bash run-tests.sh
```

This executes the full pytest suite to verify:

* Script file creation and executability
* Report file creation with correct format
* All required system information sections
* Plausible system values
* Consistent script behavior

---

## Solution Approach

The solution uses a Bash script that sequentially executes Unix commands to gather metrics, formats them, and writes to `/app/system-info.txt`.

## Author

`Name:`kyagulanyi Alan
`Email:`allankyagulanyi8@gmail.com