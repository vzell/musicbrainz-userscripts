#!/usr/bin/env python3
"""Probe that SAED's baked-in Discogs app key+secret authenticates.

Reads `_DG_APP_KEY` / `_DG_APP_SECRET` straight from the userscript (so the
secret is not duplicated here) and makes TWO read-only GETs to api.discogs.com:
one WITH the `Authorization: Discogs key=…, secret=…` header and one WITHOUT.

Since 2026-12 api.discogs.com answers 401 to an unauthenticated request, so a
working app key shows as: no-auth -> 401, with-auth -> 200. Output is appended
to debug/discogs-app-key-probe.log with an Env stamp.

Usage: python3 scripts/probe-discogs-app-key.py
"""
import datetime
import json
import re
import socket
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USERSCRIPT = ROOT / "ShowAllEntityData.user.js"
LOG = ROOT / "debug" / "discogs-app-key-probe.log"
# A long-stable public release id (Rick Astley — Never Gonna Give You Up 7").
RELEASE = "249504"
UA = "ShowAllEntityData-probe/1.0 (+https://github.com/vzell/mb-userscripts)"


def read_app_creds(text):
    key = re.search(r"const\s+_DG_APP_KEY\s*=\s*'([^']*)'", text)
    secret = re.search(r"const\s+_DG_APP_SECRET\s*=\s*'([^']*)'", text)
    return (key.group(1) if key else ""), (secret.group(1) if secret else "")


def get(url, headers):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read(400).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read(400).decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return 0, f"{type(e).__name__}: {e}"


def berlin_stamp():
    out = subprocess.run(
        ["date", "+%FT%T%:z"],
        env={"TZ": "Europe/Berlin", "PATH": "/usr/bin:/bin"},
        capture_output=True, text=True,
    )
    return out.stdout.strip()


def main():
    text = USERSCRIPT.read_text(encoding="utf-8")
    key, secret = read_app_creds(text)
    url = f"https://api.discogs.com/releases/{RELEASE}"
    masked = f"{key[:4]}…{key[-2:]}" if key else "(empty)"

    no_auth = get(url, {"User-Agent": UA, "Accept": "application/json"})
    with_auth = get(url, {
        "User-Agent": UA, "Accept": "application/json",
        "Authorization": f"Discogs key={key}, secret={secret}",
    })

    title = ""
    if with_auth[0] == 200:
        try:
            title = json.loads(with_auth[1][:400] + "}" if False else with_auth[1]).get("title", "")
        except Exception:  # noqa: BLE001
            # body is truncated to 400 chars; parse best-effort only
            m = re.search(r'"title":\s*"([^"]+)"', with_auth[1])
            title = m.group(1) if m else ""

    verdict = "PASS" if (with_auth[0] == 200 and no_auth[0] == 401) else (
        "PASS (auth 200; no-auth not 401 — Discogs may not enforce from this IP)"
        if with_auth[0] == 200 else "FAIL")

    lines = [
        f"[probe] Env: {berlin_stamp()} · {socket.gethostname()} · python urllib · n/a browser",
        f"[probe] app key {masked}, secret {'set' if secret else 'EMPTY'}",
        f"[probe] GET {url}",
        f"[probe]   no auth   -> HTTP {no_auth[0]}",
        f"[probe]   with auth -> HTTP {with_auth[0]}" + (f'  title "{title}"' if title else ""),
        f"[probe] verdict: {verdict}",
        "",
    ]
    report = "\n".join(lines)
    print(report)
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(report)


if __name__ == "__main__":
    main()
