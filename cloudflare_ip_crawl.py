#!/usr/bin/env python3

import requests
import smtplib
import ssl
from email.mime.text import MIMEText
from difflib import unified_diff
import os

# ---------------- CONFIGURATION ----------------
URL = "https://www.cloudflare.com/ips-v4"
CACHE_FILE = "cloudflare_ips_cached.txt"

SMTP_SERVER = "smtp.gmail.com"        
SMTP_PORT = 465
EMAIL_FROM = "EMAIL"
EMAIL_TO = "EMAIL"
EMAIL_PASSWORD = "APP PASSWORD"
# ------------------------------------------------

def fetch_current_ips():
    """Fetch current Cloudflare IPv4 list."""
    response = requests.get(URL)
    response.raise_for_status()
    return response.text.strip().split("\n")

def load_cached_ips():
    """Load saved IP list."""
    if not os.path.exists(CACHE_FILE):
        return None
    with open(CACHE_FILE, "r") as f:
        return f.read().strip().split("\n")

def save_ips(ips):
    """Save current list to cache."""
    with open(CACHE_FILE, "w") as f:
        f.write("\n".join(ips))

def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        server.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())

def main():
    print("[*] Checking Cloudflare IPv4 list…")

    current_ips = fetch_current_ips()
    cached_ips = load_cached_ips()

    # First run (no cache yet)
    if cached_ips is None:
        print("[+] No cached file found. Saving current list.")
        save_ips(current_ips)
        return

    # If there is a change
    if current_ips != cached_ips:
        print("[!] Change detected!")

        diff = "\n".join(unified_diff(
            cached_ips,
            current_ips,
            fromfile="old",
            tofile="new",
            lineterm=""
        ))

        email_body = (
            "Cloudflare IPv4 list has changed.\n\n"
            "URL: https://www.cloudflare.com/ips-v4\n\n"
            "Changes:\n\n"
            + diff
        )
        
        send_email("Cloudflare IP Range Change Detected", email_body)

        print("[+] Email sent. Updating cache.")
        save_ips(current_ips)

    else:
        print("[✓] No changes detected.")
        
        no_change_msg = (
            "Cloudflare IPv4 list was checked and there are no changes.\n\n"
            "URL: https://www.cloudflare.com/ips-v4\n\n"
        )

        send_email("Cloudflare IP Range — No Change", no_change_msg)
        print("[+] No-change email sent.")

if __name__ == "__main__":
    main()
