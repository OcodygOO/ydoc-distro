FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    git wget curl build-essential cpio python3 python3-pip python3-pexpect \
    locales bison flex default-jdk unzip gpg rsync \
    diffstat gettext texinfo chrpath pkg-config libncurses5 \
    xz-utils file gawk sudo sudoutils which \
  && rm -rf /var/lib/apt/lists/*

# Create build user
RUN useradd -m builder && echo "builder ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers
WORKDIR /home/builder
USER builder

# Fetch poky (minimal clone for prototype)
RUN git clone --depth 1 -b dunfell https://git.yoctoproject.org/git/poky.git poky

# Add convenience entrypoint
COPY scripts/docker-entrypoint.sh /usr/local/bin/docker-entrypoint.sh
ENTRYPOINT ["/usr/local/bin/docker-entrypoint.sh"]
CMD ["/bin/bash"]
