#!/bin/sh
# Genera client_secrets.json a partir de variables de entorno (si están definidas),
# así el client secret de Okta no queda guardado en el repositorio.
set -e
if [ -n "$OKTA_ISSUER" ] && [ -n "$OKTA_WEB_CLIENT_ID" ]; then
  python - <<'PY'
import json, os
iss = os.environ["OKTA_ISSUER"].rstrip("/")
json.dump({"web": {
    "auth_uri": iss + "/v1/authorize",
    "client_id": os.environ["OKTA_WEB_CLIENT_ID"],
    "client_secret": os.environ.get("OKTA_WEB_CLIENT_SECRET", ""),
    "redirect_uris": ["http://localhost:8090/callback"],
    "issuer": iss,
    "token_uri": iss + "/v1/token",
    "token_introspection_uri": iss + "/v1/introspect",
    "userinfo_uri": iss + "/v1/userinfo"
}}, open("/srv/client_secrets.json", "w"), indent=2)
print("client_secrets.json generado para", iss)
PY
fi
exec "$@"
