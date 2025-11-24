#!/usr/bin/env bash

cd `dirname $0`
CERT="ssl/selfsigned.crt"
KEY="ssl/selfsigned.key"

# Generazione certificati self-signed validi 100 anni (36500 giorni)
if [ ! -f "$CERT" ] || [ ! -f "$KEY" ]; then
    if [ ! -d "ssl" ]; then
      mkdir ssl
    fi
    echo "Nessun certificato trovato. Generazione in corso (validità: 100 anni)..."

    openssl req -x509 -newkey rsa:2048 -nodes \
      -keyout "$KEY" \
      -out "$CERT" \
      -days 36525 \
      -subj "/CN=homeassistant.local"

    echo "Certificati generati!"
    pwd
    ls -l
    ls -l ssl
fi

python3 /https_redir.py