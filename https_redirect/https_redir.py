import ssl
from aiohttp import web, ClientSession

TARGET = "http://localhost:8123"  # Home Assistant nel docker interno

async def handle(request):
    path = request.rel_url
    url = f"{TARGET}{path}"

    async with ClientSession() as session:
        async with session.request(
            request.method,
            url,
            headers=request.headers,
            allow_redirects=False,
            data=await request.read()
        ) as resp:
            body = await resp.read()
            return web.Response(
                status=resp.status,
                headers=resp.headers,
                body=body
            )

def main():
    sslctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    sslctx.load_cert_chain("/ssl/selfsigned.crt", "/ssl/selfsigned.key")

    app = web.Application()
    app.router.add_route("*", "/{tail:.*}", handle)

    web.run_app(app, host="0.0.0.0", port=443, ssl_context=sslctx)

if __name__ == "__main__":
    main()