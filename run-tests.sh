#!/bin/bash
set -e

# Install Python + pip + pytest for testing
apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y python3 python3-pip
pip3 install --quiet pytest==8.2.2

# Run the script once to generate the report
/app/system-report.sh

# Run tests
pytest -v tests
