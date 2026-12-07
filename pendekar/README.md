# Pendekar – Meta Marketing API

Business portfolio: **Pendekar Tradisi Resources** (`1344965029019006`, verified)
System user: **Pendekar** (`122099547099535258`), app "Pendekar Marketing API Claude"

## Assets the token can reach

| Type | Name | ID |
|---|---|---|
| Ad account | Razi SuamiSihat 1 (MYR) | `act_290283643021594` |
| Page (client) | REJAL | `780022455194320` |
| Page (client) | Dr. MIT Ring | `349208008279050` |
| Pixel | Drmit BCL | `1988771765130830` |
| Pixel | REJAL BCL | `1052585164340970` |
| Pixel | drmitring.com pixel | `941782917647631` |
| Pixel | MenSS Care Cream | `1109844545067176` |
| Pixel | Rejal BCl (inactive since Sep 2026) | `2343229159752195` |
| Pixel | DRMITRING.COM (never fired) | `954306797308897` |

Token permissions: `ads_management`, `ads_read`, `business_management`,
`pages_show_list`, `pages_read_engagement`, `pages_manage_ads`.

## Token – never commit it

- **Claude cloud:** use the environment **"Pendekar Meta Ads"**. The token is saved there as a
  Network secret for `graph.facebook.com` (header `Authorization: Bearer …`) and is added to
  requests automatically. Nothing else to set up.
- **Locally:** `export META_ACCESS_TOKEN=...` before running (or put it in a `.env` file, which is git-ignored).

## Check the connection

```bash
python3 pendekar/meta_check.py          # readable report
python3 pendekar/meta_check.py --json   # raw JSON
```
