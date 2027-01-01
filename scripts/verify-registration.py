import os, json, urllib.request, urllib.parse, urllib.error

key = os.environ.get("ZEFFY_API_KEY", "").strip()
if not key or not key.startswith("zeffy_") or any(c.isspace() for c in key):
    raise SystemExit("Secret missing or incorrectly formatted; expected raw Zeffy key.")
campaign = "154ec7cb-1adf-453d-a23b-e4a256b6d8e6"
params = {"campaign": campaign, "currency": "usd", "status": "succeeded", "limit": 10}
url = "https://api.zeffy.com/api/v1/payments?" + urllib.parse.urlencode(params)
req = urllib.request.Request(url, headers={"Authorization": "Bearer " + key, "Accept": "application/json", "User-Agent": "NWCCA-Registration-Counter/1.0"})
try:
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
        print("Payments HTTP status:", response.status)
except urllib.error.HTTPError as exc:
    print("Payments HTTP status:", exc.code)
    print("Response content type:", exc.headers.get_content_type())
    try:
        error = json.loads(exc.read(65536)).get("error", {})
        allowed = {"invalid_api_key", "authentication_error", "invalid_request_error", "permission_denied", "forbidden", "rate_limit_error", "resource_missing"}
        for field in ("type", "code"):
            value = error.get(field)
            if isinstance(value, str) and value in allowed:
                print(field + ":", value)
    except (ValueError, AttributeError):
        print("Non-JSON or unexpected error response; no response body printed.")
    raise SystemExit(1)

# Print only known schema keys, never values or arbitrary customer-controlled keys.
allowed = set("data object id items results payments has_more hasMore next_cursor nextCursor pagination total count status campaign campaignId campaign_id quantity tickets ticket line_items lineItems items purchase purchases order orders order_items orderItems order_details orderDetails ticketing ticketingId amount amount_refunded amountRefunded refunded refund refunds refundedQuantity refunded_quantity name label type price unit_price unitPrice product products description currency created created_at metadata payment paymentId payment_id details paymentDetails payment_details payment_items paymentItems ticket_items ticketItems".split())
def shape(value, depth=0):
    if depth > 7:
        return type(value).__name__
    if isinstance(value, dict):
        return {k: shape(v, depth+1) for k,v in value.items() if k in allowed}
    if isinstance(value, list):
        return [shape(value[0], depth+1)] if value else []
    return type(value).__name__
print("Response structure (allowlisted field names only):", json.dumps(shape(result)))
print("Payments authorization test succeeded.")
