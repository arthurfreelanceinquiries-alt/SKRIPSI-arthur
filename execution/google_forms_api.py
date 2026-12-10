#!/usr/bin/env python3
"""
google_forms_api.py
Direct Google Forms & Drive REST integration for Arthur Reezan's Thesis Survey.

Uses pure Python stdlib (`urllib`, `json`) with OAuth2 token reuse/refresh.
Important: Uses `https://www.googleapis.com/auth/drive` (NOT `forms.body`, which
triggers 400 invalid_scope / 403 restricted_client on this OAuth project).
"""

import argparse
import base64
import hashlib
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import webbrowser

REPO_ROOT = Path(__file__).resolve().parent.parent
CREDENTIALS_CANDIDATES = [
    REPO_ROOT / "credentials.json",
    Path.home() / ".gemini" / "antigravity" / "google_auth" / "google_client_secret.json",
    Path.home() / ".hermes" / "profiles" / "skripsi-orchestrator" / "google_client_secret.json",
    Path.home() / ".hermes" / "google_client_secret.json",
]
TOKEN_CANDIDATES = [
    REPO_ROOT / ".tmp" / "forms_token.json",
    Path.home() / ".gemini" / "antigravity" / "google_auth" / "google_token.json",
    Path.home() / ".hermes" / "profiles" / "skripsi-orchestrator" / "google_token.json",
    Path.home() / ".hermes" / "google_token.json",
]
PRIMARY_LOCAL_TOKEN = REPO_ROOT / ".tmp" / "forms_token.json"

SCOPES = " ".join([
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents",
])
REDIRECT_PORT = 8085
REDIRECT_URI = f"http://localhost:{REDIRECT_PORT}/oauth2callback"
DEFAULT_FORM_ID = "1W23UT6NnR1xchMGuQK_cIVctXGI3xPfPAUwsUJ7Z0Ws"


class OAuthCallbackHandler(BaseHTTPRequestHandler):
    auth_code = None

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed.query)
        if "code" in params:
            OAuthCallbackHandler.auth_code = params["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(
                b"<html><body style='font-family:sans-serif;text-align:center;padding:50px;'>"
                b"<h2 style='color:#2e7d32;'>Otentikasi Google API Berhasil!</h2>"
                b"<p>Anda dapat menutup tab ini dan kembali ke terminal.</p></body></html>"
            )
        else:
            error = params.get("error", ["Unknown error"])[0]
            self.send_response(400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<h3>Gagal otentikasi: {error}</h3>".encode("utf-8"))

    def log_message(self, format, *args):
        pass


def load_oauth_client(token_data=None):
    """Resolve client_id and client_secret from env, token payload, or credentials files."""
    cid = os.environ.get("GOOGLE_CLIENT_ID")
    csec = os.environ.get("GOOGLE_CLIENT_SECRET")
    if cid and csec:
        return cid, csec

    if token_data and token_data.get("client_id") and token_data.get("client_secret"):
        return token_data["client_id"], token_data["client_secret"]

    for path in CREDENTIALS_CANDIDATES:
        if path.exists():
            try:
                creds = json.loads(path.read_text(encoding="utf-8"))
                data = creds.get("installed") or creds.get("web") or creds
                if data.get("client_id") and data.get("client_secret"):
                    return data["client_id"], data["client_secret"]
            except Exception:
                continue

    return None, None


def _is_token_valid(data):
    """Support both `expires_at` epoch and Google `expiry` ISO timestamp."""
    if data.get("expires_at"):
        return float(data["expires_at"]) > time.time() + 60
    expiry = data.get("expiry")
    if expiry:
        try:
            exp_dt = datetime.fromisoformat(expiry.replace("Z", "+00:00"))
            if exp_dt.tzinfo is None:
                exp_dt = exp_dt.replace(tzinfo=timezone.utc)
            return exp_dt.timestamp() > time.time() + 60
        except Exception:
            return False
    return False


def _extract_access_token(data):
    return data.get("access_token") or data.get("token")


def refresh_access_token(token_data, token_path):
    refresh_tok = token_data.get("refresh_token")
    if not refresh_tok:
        return None
    client_id, client_secret = load_oauth_client(token_data)
    if not client_id or not client_secret:
        return None

    token_uri = token_data.get("token_uri", "https://oauth2.googleapis.com/token")
    payload = urllib.parse.urlencode({
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_tok,
        "grant_type": "refresh_token",
    }).encode("utf-8")

    req = urllib.request.Request(token_uri, data=payload, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            res = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print(f"[WARN] Gagal refresh token di {token_path}: {exc}", file=sys.stderr)
        return None

    updated = dict(token_data)
    new_tok = res["access_token"]
    expires_in = int(res.get("expires_in", 3600))
    if "token" in updated:
        updated["token"] = new_tok
        updated["expiry"] = datetime.fromtimestamp(time.time() + expires_in, tz=timezone.utc).isoformat()
    else:
        updated["access_token"] = new_tok
        updated["expires_at"] = time.time() + expires_in

    token_path.parent.mkdir(parents=True, exist_ok=True)
    token_path.write_text(json.dumps(updated, indent=2), encoding="utf-8")
    return new_tok


def authenticate():
    for path in TOKEN_CANDIDATES:
        if not path.exists():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            tok = _extract_access_token(data)
            if tok and _is_token_valid(data):
                return tok
            refreshed = refresh_access_token(data, path)
            if refreshed:
                return refreshed
        except Exception as exc:
            print(f"[WARN] Gagal membaca token {path}: {exc}", file=sys.stderr)

    client_id, client_secret = load_oauth_client()
    if not client_id or not client_secret:
        print(
            "[ERROR] Tidak ada token aktif dan client_secret tidak ditemukan. "
            "Letakkan google_client_secret.json di ~/.gemini/antigravity/google_auth/.",
            file=sys.stderr,
        )
        sys.exit(1)

    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode("utf-8")).digest()
    ).decode("utf-8").rstrip("=")

    auth_params = {
        "client_id": client_id,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": SCOPES,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
        "access_type": "offline",
        "prompt": "consent",
    }
    auth_url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(auth_params)

    server = HTTPServer(("localhost", REDIRECT_PORT), OAuthCallbackHandler)
    server.timeout = 180

    print("\n" + "=" * 70, flush=True)
    print("BUKA LINK INI UNTUK OTORISASI GOOGLE API (SCOPE DRIVE):", flush=True)
    print(auth_url, flush=True)
    print("=" * 70 + "\n", flush=True)

    try:
        webbrowser.open(auth_url)
    except Exception:
        pass

    while not OAuthCallbackHandler.auth_code:
        server.handle_request()

    auth_code = OAuthCallbackHandler.auth_code
    server.server_close()

    payload = urllib.parse.urlencode({
        "client_id": client_id,
        "client_secret": client_secret,
        "code": auth_code,
        "code_verifier": verifier,
        "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI,
    }).encode("utf-8")

    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=payload, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        res = json.loads(resp.read().decode("utf-8"))

    expires_in = int(res.get("expires_in", 3600))
    token_payload = {
        "token": res["access_token"],
        "refresh_token": res.get("refresh_token", ""),
        "token_uri": "https://oauth2.googleapis.com/token",
        "client_id": client_id,
        "client_secret": client_secret,
        "scopes": SCOPES.split(),
        "expiry": datetime.fromtimestamp(time.time() + expires_in, tz=timezone.utc).isoformat(),
        "type": "authorized_user",
    }
    PRIMARY_LOCAL_TOKEN.parent.mkdir(parents=True, exist_ok=True)
    PRIMARY_LOCAL_TOKEN.write_text(json.dumps(token_payload, indent=2), encoding="utf-8")
    os.chmod(PRIMARY_LOCAL_TOKEN, 0o600)
    return token_payload["token"]


def _api_request(token, url, method="GET", body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="ignore")
        print(f"[ERROR] HTTP {exc.code} pada {url}: {err_body}", file=sys.stderr)
        sys.exit(1)


def extract_form_id(input_str):
    if not input_str:
        return DEFAULT_FORM_ID
    s = input_str.strip()
    if "docs.google.com/forms" in s:
        parts = s.split("/")
        if "d" in parts:
            d_idx = parts.index("d")
            if d_idx + 1 < len(parts):
                return parts[d_idx + 1]
    return s


def list_forms(token, name_filter="", max_results=20):
    query = "mimeType='application/vnd.google-apps.form' and trashed=false"
    if name_filter:
        safe = name_filter.replace("'", "\\'")
        query += f" and name contains '{safe}'"
    params = urllib.parse.urlencode({
        "q": query,
        "fields": "files(id,name,createdTime,modifiedTime,webViewLink)",
        "pageSize": max_results,
        "orderBy": "modifiedTime desc",
    })
    return _api_request(token, f"https://www.googleapis.com/drive/v3/files?{params}")


def get_form(token, form_id):
    return _api_request(token, f"https://forms.googleapis.com/v1/forms/{form_id}")


def count_responses(token, form_id):
    """Privacy-safe response count: retrieves only responseId counts, never answers."""
    total = 0
    page_token = None
    while True:
        params = {"fields": "responses(responseId),nextPageToken", "pageSize": 500}
        if page_token:
            params["pageToken"] = page_token
        qs = urllib.parse.urlencode(params)
        res = _api_request(token, f"https://forms.googleapis.com/v1/forms/{form_id}/responses?{qs}")
        total += len(res.get("responses", []))
        page_token = res.get("nextPageToken")
        if not page_token:
            break
    return total


def update_info(token, form_id, title=None, description=None, yes_live=False):
    if not yes_live:
        print("[BLOCKED] Tambah --yes-live untuk menulis ke form live.", file=sys.stderr)
        sys.exit(1)
    current = get_form(token, form_id)
    rev_id = current.get("revisionId")
    info = {}
    mask = []
    if title is not None:
        info["title"] = title
        mask.append("title")
    if description is not None:
        info["description"] = description
        mask.append("description")
    if not mask:
        print("[ERROR] Berikan --title dan/atau --description.", file=sys.stderr)
        sys.exit(1)

    body = {
        "includeFormInResponse": True,
        "writeControl": {"requiredRevisionId": rev_id},
        "requests": [{"updateFormInfo": {"info": info, "updateMask": ",".join(mask)}}],
    }
    return _api_request(
        token,
        f"https://forms.googleapis.com/v1/forms/{form_id}:batchUpdate",
        method="POST",
        body=body,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Google Forms API Manager (Drive-scope pure stdlib)")
    parser.add_argument(
        "action",
        choices=["auth", "list", "get", "responses", "update-info"],
        help="Aksi: auth, list, get, responses, atau update-info",
    )
    parser.add_argument("--form-id", default=DEFAULT_FORM_ID, help="URL Form atau Form ID")
    parser.add_argument("--name", default="", help="Filter nama form untuk list")
    parser.add_argument("--max", type=int, default=20, help="Batas hasil list")
    parser.add_argument("--count-only", action="store_true", help="Hanya cetak jumlah respons tanpa ID/isi")
    parser.add_argument("--title", default=None, help="Judul baru untuk update-info")
    parser.add_argument("--description", default=None, help="Deskripsi baru untuk update-info")
    parser.add_argument("--yes-live", action="store_true", help="Konfirmasi eksplisit penulisan ke form live")

    args = parser.parse_args()
    tok = authenticate()

    if args.action == "auth":
        print("OK: OAuth token aktif dan siap digunakan.")
    elif args.action == "list":
        print(json.dumps(list_forms(tok, args.name, args.max), indent=2, ensure_ascii=False))
    elif args.action == "get":
        fid = extract_form_id(args.form_id)
        print(json.dumps(get_form(tok, fid), indent=2, ensure_ascii=False))
    elif args.action == "responses":
        fid = extract_form_id(args.form_id)
        if args.count_only:
            cnt = count_responses(tok, fid)
            print(json.dumps({"formId": fid, "response_count": cnt}, indent=2))
        else:
            res = _api_request(tok, f"https://forms.googleapis.com/v1/forms/{fid}/responses")
            print(json.dumps(res, indent=2, ensure_ascii=False))
    elif args.action == "update-info":
        fid = extract_form_id(args.form_id)
        res = update_info(tok, fid, title=args.title, description=args.description, yes_live=args.yes_live)
        print(json.dumps({
            "status": "updated",
            "formId": fid,
            "revisionId": (res.get("form") or {}).get("revisionId"),
        }, indent=2))
