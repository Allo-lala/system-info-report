import os
import re
import subprocess

def test_kernel_version_matches_system():
    """Ensure the kernel version matches uname -r."""
    with open("/app/system-info.txt") as f:
        content = f.read()
    real_kernel = subprocess.getoutput("uname -r")
    assert f"Kernel Version: {real_kernel}" in content, "Kernel version does not match system value"

def test_date_matches_system():
    """Ensure the date field is dynamically generated (matches system date substring)."""
    with open("/app/system-info.txt") as f:
        content = f.read()
    real_date = subprocess.getoutput("date")
    # Just check substring, since exact second may differ
    assert real_date.split()[0] in content, "Date does not appear to come from system command"
    
def test_hostname_matches_system():
    """Ensure the hostname in report matches the real system hostname."""
    with open("/app/system-info.txt") as f:
        content = f.read()

    real_hostname = subprocess.getoutput("hostname")
    assert f"Hostname: {real_hostname}" in content, "Hostname does not match system value"


def test_script_file_exists():
    """Test that the bash script was created."""
    script_path = "/app/system-report.sh"
    assert os.path.exists(script_path), "system-report.sh was not created"
    assert os.access(script_path, os.X_OK), "system-report.sh is not executable"

def test_report_file_exists():
    """Test that the report file was created."""
    report_path = "/app/system-info.txt"
    assert os.path.exists(report_path), "system-info.txt was not created"

def test_report_has_correct_sections():
    """Test that the report contains all required sections."""
    with open("/app/system-info.txt", "r") as f:
        content = f.read()
    
    required_sections = [
        "SYSTEM INFORMATION REPORT",
        "Date and Time:",
        "Hostname:",
        "Kernel Version:",
        "Total Memory:",
        "Disk Usage:",
        "Current Directory:",
        "Running Processes:"
    ]
    
    for section in required_sections:
        assert section in content, f"Missing section: {section}"

def test_report_content_format():
    """Test that the report content is properly formatted."""
    with open("/app/system-info.txt", "r") as f:
        lines = f.readlines()
    
    # Check header format
    assert "SYSTEM INFORMATION REPORT" in lines[0], "Missing report header"
    assert "========================" in lines[1], "Missing separator line"
    
    # Check that each info line has a value after the colon
    for line in lines[2:]:
        if line.strip() and ':' in line:
            key, value = line.split(':', 1)
            assert value.strip(), f"Empty value for {key}"

def test_script_produces_same_output():
    """Test that running the script again produces consistent output."""
    # Run the script
    result1 = subprocess.run(["bash", "system-report.sh"], capture_output=True, text=True)
    assert result1.returncode == 0, "Script failed to run"
    
    # Read the report
    with open("/app/system-info.txt", "r") as f:
        content1 = f.read()
    
    # Run script again
    result2 = subprocess.run(["bash", "system-report.sh"], capture_output=True, text=True)
    
    # Read report again
    with open("/app/system-info.txt", "r") as f:
        content2 = f.read()
    
    # Some values will change (like date/time, processes), but structure should be same
    lines1 = content1.split('\n')
    lines2 = content2.split('\n')
    
    # Check structure is identical
    assert len(lines1) == len(lines2), "Report structure changed between runs"
    assert lines1[0] == lines2[0], "Header changed"
    assert lines1[1] == lines2[1], "Separator changed"

def test_system_values_are_plausible():
    """Test that system values are plausible (not empty or absurd)."""
    with open("/app/system-info.txt", "r") as f:
        content = f.read()
    
    # Check memory value (should be in format like "1.2G" or "123M")
    memory_match = re.search(r"Total Memory: (.+)", content)
    assert memory_match, "Memory information missing"
    memory_value = memory_match.group(1)
    assert memory_value, "Memory value is empty"
    
    # Check disk usage (should be percentage like "45%")
    disk_match = re.search(r"Disk Usage: (.+)", content)
    assert disk_match, "Disk usage information missing"
    disk_value = disk_match.group(1)
    assert disk_value, "Disk usage value is empty"
    
    # Check processes count (should be a number)
    processes_match = re.search(r"Running Processes: (\d+)", content)
    assert processes_match, "Processes count missing"
    processes_value = int(processes_match.group(1))
    assert processes_value > 0, "Processes count should be positive"

def test_current_directory_correct():
    """Test that current directory is correctly reported as /app."""
    with open("/app/system-info.txt", "r") as f:
        content = f.read()
    
    assert "Current Directory: /app" in content, "Current directory not correctly reported as /app"

def test_script_uses_required_commands():
    """Ensure the script actually uses required system commands."""
    with open("/app/system-report.sh") as f:
        script_content = f.read()

    required_cmds = ["date", "hostname", "uname", "free", "df", "pwd", "ps"]
    for cmd in required_cmds:
        assert cmd in script_content, f"Missing required command: {cmd}"
