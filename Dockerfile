FROM ubuntu:20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=UTC

# Update and install packages
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    nodejs \
    npm \
    git \
    curl \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip3 install numpy pandas scikit-learn jupyter

# Install Node.js packages
# Install basic Node.js tools needed for the labspace
RUN npm install -g npm

# Create workspace directory
WORKDIR /workspace

# Create empty requirements file if it doesn't exist
RUN touch ./requirements.txt

# Install Python requirements if file exists
RUN if [ -f ./requirements.txt ]; then pip install -r ./requirements.txt; fi

# Copy the current directory contents into the container at /workspace
COPY . /workspace

# Expose port for web applications
EXPOSE 8080

# Define default command
CMD ["tail", "-f", "/dev/null"]