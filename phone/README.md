# Phone-side scanner

Zero-build static PWA — serve `index.html` over HTTPS and open on any phone.

## Serving locally over HTTPS

Modern browsers block `getUserMedia` on plain `http://` (except `localhost`).
For LAN testing, use `mkcert` or any local reverse-proxy that terminates TLS:

```bash
# Any static server works. Below uses python's stdlib server behind a tunnel.
cd phone
python3 -m http.server 8000
# then expose over HTTPS with cloudflared, ngrok, or your own reverse proxy.
```

## Compatibility

- iOS Safari 15+
- Chrome / Edge / Firefox on Android from the last two years
- Desktop browsers work too if you have a webcam (useful for smoke tests)

## Wire version negotiation

`WIRE_VERSION` at the top of `index.html` MUST match `bridge.schema.WIRE_VERSION`
on the desktop. Bumping the version on either side without bumping the other
makes the scanner reject payloads with `unsupported wire version: N` — that
error surface is deliberate and worth much more than silently displaying stale
fields.
