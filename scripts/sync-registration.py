"""Fetch event registrations. Publish aggregate data only; fail closed on unknown ticket/refund formats."""
import datetime as dt
import json
import os
import pathlib
import urllib.parse
import urllib.request
import urllib.error

CAMPAIGN = "154ec7cb-1adf-453d-a23b-e4a256b6d8e6"
KEY = os.environ.get("ZEFFY_API_KEY", "").strip()
def integer(x):
    return isinstance(x, int) and not isinstance(x, bool)
def require(ok, message):
    if not ok:
        raise ValueError(message)
def get(path, params=None):
    url = "https://api.zeffy.com/api/v1/" + path
    if params: url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + KEY, "Accept": "application/json", "User-Agent": "NWCCA-Registration-Counter/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.load(response)

def list_payments():
    cursor, seen, cursors = None, set(), set()
    for _ in range(500):
        params = {"campaign": CAMPAIGN, "currency": "usd", "status": "succeeded", "limit": 100}
        if cursor: params["starting_after"] = cursor
        page = get("payments", params)
        require(isinstance(page.get("data"), list), "Unknown payment list schema")
        for p in page["data"]:
            require(isinstance(p, dict) and p.get("campaign_id") == CAMPAIGN and p.get("status") == "succeeded", "Unexpected payment outside selected campaign or status")
            pid = p.get("id")
            require(isinstance(pid, str) and bool(pid) and pid not in seen, "Missing or duplicate payment ID")
            seen.add(pid)
            yield p
        require(isinstance(page.get("has_more"), bool), "Missing pagination flag")
        if not page["has_more"]: return
        cursor = page.get("next_cursor")
        require(isinstance(cursor, str) and cursor and cursor not in cursors, "Invalid pagination cursor")
        cursors.add(cursor)
    raise ValueError("Pagination safety limit reached")

def count_payment(p):
    items = p.get("items")
    require(isinstance(items, list) and bool(items), "Payment lacks line items")
    refunds = p.get("refunds")
    require(isinstance(refunds, list), "Refund information missing")
    # Do not infer headcounts from dollar amounts or subtract ambiguous partial refunds.
    require(not refunds, "Refunded payment needs verified ticket-level reconciliation")
    total = 0
    for item in items:
        kind = item.get("type")
        if kind in ("donation", "tip", "tax", "fee"): continue
        require(kind in ("ticket", "ticketing", "event_ticket"), "Unrecognized line-item type; verify schema")
        ticket = item.get("ticket") or item.get("ticketing") or {}
        quantity = item.get("quantity")
        if quantity is None and isinstance(ticket, dict):
            quantity = ticket.get("quantity")
        # A single list entry is not necessarily a single ticket.
        require(integer(quantity) and quantity > 0, "Ticket quantity not exposed; inspect payment detail schema")
        total += quantity
    return total

def main():
    require(KEY.startswith("zeffy_") and not any(c.isspace() for c in KEY), "Missing or malformed API key")
    total = 0
    for p in list_payments():
        # Detail endpoint may supply fields omitted from the list representation.
        try:
            total += count_payment(p)
        except ValueError:
            detail = get("payments/" + urllib.parse.quote(p["id"], safe=""))
            if isinstance(detail.get("data"), dict): detail = detail["data"]
            require(detail.get("campaign_id") == CAMPAIGN and detail.get("status") == "succeeded", "Unexpected payment detail")
            total += count_payment(detail)
    stamp = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    path = pathlib.Path("data/cny-2027-registration.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps({"registeredCount": total, "registrationUpdated": stamp}, indent=2) + "\n", encoding="utf-8")
    print("Verified aggregate attendee count:", total)
if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        raise SystemExit("API HTTP error: " + str(e.code)) from None
    except ValueError as e:
        # Only fixed validation errors, not raw API responses or values.
        message = str(e) if not isinstance(e, json.JSONDecodeError) else "Invalid JSON response"
        raise SystemExit(message) from None
    except Exception:
        raise SystemExit("Registration sync failed; no aggregate published.") from None
