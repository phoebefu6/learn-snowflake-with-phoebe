"""Builder session 1, run locally: what the trial balance buys, using the course credits engine's Python twin.
The 400 USD trial balance is the signup page's default (read 7 December 2026); 3.00 USD per credit is the
Enterprise on-demand price for AWS US East (Northern Virginia) from the Service Consumption Table."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
import credits_ref as C
D = json.load(open(os.path.join(H, "quillbank-day.json")))
price = D["price"]["usd_per_credit"]
balance = 400.0
print("trial balance USD", balance, "at", price, "USD per credit =", round(balance / price, 1), "credits")
print("one XS warehouse running a full hour =", D["rates"]["gen1"]["XS"], "credit;", "an XS left on for 30 days =", D["rates"]["gen1"]["XS"] * 24 * 30, "credits")
S = C.sessions(D)
tot = 0
for sid, v in S.items():
    tot += v["credits"]
    print(sid, "about", round(v["credits"], 3), "credits")
print("all eight builder sessions about", round(tot, 3), "credits =", round(tot * price, 2), "USD")
