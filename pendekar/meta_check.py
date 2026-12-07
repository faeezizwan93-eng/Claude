#!/usr/bin/env python3
"""Check the Meta Marketing API connection for Pendekar Tradisi Resources.

Token handling (the token is NEVER stored in this repo):
  * Claude cloud environment "Pendekar Meta Ads": the token is a Network secret
    for graph.facebook.com and is attached to requests automatically. No setup.
  * Running locally: copy .env.example to .env and paste the token there
    (.env is git-ignored), or export META_ACCESS_TOKEN=<token>.

Usage:
  python3 pendekar/meta_check.py          # human-readable report
  python3 pendekar/meta_check.py --json   # raw JSON
"""
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://graph.facebook.com/v21.0"
BUSINESS_ID = "1344965029019006"  # Pendekar Tradisi Resources
EXPECTED_AD_ACCOUNT = "Razi SuamiSihat 1"
ACCOUNT_STATUS = {1: "active", 2: "disabled", 3: "unsettled", 7: "pending review",
                  9: "in grace period", 100: "pending closure", 101: "closed"}


def load_dotenv():
    """Read META_ACCESS_TOKEN from a local, git-ignored .env file if present."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    if os.path.exists(path):
        for line in open(path):
            k, _, v = line.strip().partition("=")
            if k == "META_ACCESS_TOKEN" and v and not os.environ.get(k):
                os.environ[k] = v.strip().strip('"').strip("'")


def get(path):
    req = urllib.request.Request(f"{API}/{path}")
    token = os.environ.get("META_ACCESS_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            msg = json.loads(body)["error"]["message"]
        except Exception:
            msg = body[:300]
        raise SystemExit(f"Meta API error on /{path.split('?')[0]} (HTTP {e.code}): {msg}")


def main():
    load_dotenv()
    b = BUSINESS_ID
    data = {
        "me": get("me?fields=name,id"),
        "business": get(f"{b}?fields=name,verification_status"),
        "ad_accounts": get("me/adaccounts?fields=name,account_id,account_status,currency,business").get("data", []),
        "pages": get("me/accounts?fields=name,id,tasks").get("data", []),
        "pixels": get(f"{b}/adspixels?fields=name,id,last_fired_time").get("data", []),
        "permissions": [p["permission"] for p in get("me/permissions").get("data", [])
                        if p.get("status") == "granted"],
    }
    if "--json" in sys.argv:
        print(json.dumps(data, indent=2))
        return

    print(f"Token user : {data['me']['name']} ({data['me']['id']})")
    biz = data["business"]
    print(f"Business   : {biz['name']} ({biz['id']}), {biz.get('verification_status')}")
    print("\nAd accounts:")
    for a in data["ad_accounts"]:
        st = ACCOUNT_STATUS.get(a.get("account_status"), a.get("account_status"))
        print(f"  - {a['name']}  {a['id']}  {st}  {a.get('currency')}")
    if not any(a["name"] == EXPECTED_AD_ACCOUNT for a in data["ad_accounts"]):
        print(f"  !! expected ad account '{EXPECTED_AD_ACCOUNT}' not found")
    print("\nPages:")
    for p in data["pages"]:
        print(f"  - {p['name']}  {p['id']}")
    print("\nPixels:")
    for px in data["pixels"]:
        print(f"  - {px['name']}  {px['id']}  last fired: {px.get('last_fired_time', 'never')}")
    print("\nPermissions:", ", ".join(data["permissions"]))


if __name__ == "__main__":
    main()
