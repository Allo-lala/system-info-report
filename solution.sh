#!/bin/bash
set -e

{
  echo "SYSTEM INFORMATION REPORT"
  echo "========================"
  echo "Date and Time: $(date)"
  echo "Hostname: $(hostname)"
  echo "Kernel Version: $(uname -r)"
  echo "Total Memory: $(free -h | awk '/Mem:/ {print $2}')"
  echo "Disk Usage:"
  df -h /
  echo "Current Directory: $(pwd)"
  echo "Running Processes: $(ps -e --no-headers | wc -l)"
} > system-info.txt
