# Repo notes for Claude

## Pendekar (Meta Marketing API)
- Details and asset IDs: `pendekar/README.md`. Connection check: `python3 pendekar/meta_check.py`.
- Run Pendekar work in the cloud environment **"Pendekar Meta Ads"**: its Network secret attaches the
  token to every request to graph.facebook.com, so call the Graph API with no token in the URL or headers.
- Never write, print, or commit a Meta token. Never ask the user to paste one in chat.
- The token has `ads_management`: confirm with the user before creating, editing, pausing or spending on anything.
