
FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install -y \
    openssh-server \
    git \
    curl \
    python3 \
    python3-pip \
    sqlite3 && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash dev

RUN mkdir -p /home/dev/.ssh

COPY authorized_key /home/dev/.ssh/authorized_keys

RUN chown -R dev:dev /home/dev/.ssh && \
    chmod 700 /home/dev/.ssh && \
    chmod 600 /home/dev/.ssh/authorized_keys

RUN mkdir -p /home/dev/workspace && \
    chown -R dev:dev /home/dev/workspace

RUN mkdir -p /run/sshd

RUN sed -i 's/^#*PubkeyAuthentication.*/PubkeyAuthentication yes/' /etc/ssh/sshd_config

EXPOSE 22

CMD ["/usr/sbin/sshd", "-D"]
