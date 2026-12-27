FROM ubuntu:26.04

RUN apt-get update \
    && apt-get install -y --no-install-recommends asterisk asterisk-core-sounds-en-gsm \
    && rm -rf /var/lib/apt/lists/* \
    && install -d -o asterisk -g asterisk /run/asterisk

USER asterisk

CMD ["asterisk", "-f"]
