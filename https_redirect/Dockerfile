FROM python:3.11-slim

# Install OpenSSL per generare certificati
RUN apt-get update && apt-get install -y openssl && apt-get clean

# Installa solo ciò che serve
RUN pip install aiohttp aiohttp_proxy

COPY run.sh /run.sh
COPY https_redir.py /https_redir.py

RUN chmod +x /run.sh

CMD ["/run.sh"]