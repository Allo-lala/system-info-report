FROM ubuntu:22.04

# Install only tools needed by the bash script
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    coreutils \
    procps \
    hostname \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Create working directory
WORKDIR /app

# Default command just opens a shell
CMD ["/bin/bash"]
# The actual task is run by the test script, which is not baked into the image
# This allows the agent to create the bash script at runtime
#COPY run-tests.sh /app/run-tests.sh
#RUN chmod +x /app/run-tests.sh
#CMD ["/app/run-tests.sh"]