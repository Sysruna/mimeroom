![mimeroom banner](assets/banner.svg)

# mimeroom

Zero-GPU client-side VRM 1.0 viseme timeline generator, CC BY 4.0 asset attribution guard, and privacy-fuzzed spatial presence room with MCP 2026-07-28.

- **License**: Apache-2.0 (Python standard library only, zero runtime dependencies)
- **Standalone Default Port**: `:8804`
- **Contracts**: Draft 2020-12 `v0.2.2` (`schemas/contracts/contracts.lock.json`)
- **Protocols**: HTTP/1.1, RFC 9457 `application/problem+json`, Stateless MCP `2026-07-28`

## Quickstart (Standalone)
```bash
python3 -m mimeroom.cli serve --host 127.0.0.1 --port 8804
curl -fsS http://127.0.0.1:8804/health
curl -fsS http://127.0.0.1:8804/.well-known/sysruna-service.json
```

## EreOn MSA Integration
Configure `MIMEROOM_URL=http://labs-mimeroom:8804` and `EREON_LABS_REGISTRY=1` on `Sysruna/ereon`.

## Verification
```bash
python3 tools/verify_contracts.py
python3 tools/verify_license_zones.py
python3 -m unittest discover -s tests -v
```

- Portal: https://www.sysruna.com/oss/mimeroom
