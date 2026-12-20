"""SEO Migration Redirect Checker
Reads URL mapping CSV with old_url,new_url columns.
Checks status code, redirect chain hops, final URL match.
Usage: python redirect_checker.py mapping.csv
"""
import csv, sys, requests

def check(old_url, expected_new):
    try:
        r = requests.get(old_url, allow_redirects=True, timeout=15)
        hops = len(r.history)
        first_status = r.history[0].status_code if r.history else r.status_code
        return {
            "old_url": old_url,
            "expected_new": expected_new,
            "final_url": r.url,
            "first_status": first_status,
            "hops": hops,
            "match": r.url.rstrip("/") == expected_new.rstrip("/"),
            "issue": "Chain" if hops > 1 else ("Wrong Final URL" if r.url.rstrip("/") != expected_new.rstrip("/") else "OK"),
        }
    except Exception as e:
        return {"old_url": old_url, "expected_new": expected_new, "final_url": "", "first_status": "", "hops": "", "match": False, "issue": str(e)}

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "mapping.csv"
    with open(input_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        print(check(row["old_url"], row["new_url"]))
