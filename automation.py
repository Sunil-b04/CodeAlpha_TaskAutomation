# ============================================================
#   TASK AUTOMATION SCRIPTS — CodeAlpha Python Internship
#   Author: CodeAlpha Intern
# ============================================================

import os
import shutil
import re
from datetime import datetime
from urllib.request import urlopen, Request
from urllib.error   import URLError
from html.parser    import HTMLParser

LOG_FILE = "automation_log.txt"

def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{ts}] {msg}\n")

# ══════════════════════════════════════════════════════════════
#  AUTOMATION 1 ── Move .jpg / .jpeg files to a sub-folder
# ══════════════════════════════════════════════════════════════
def move_jpg_files():
    print("\n  📁  AUTOMATION 1 — Move JPG Files")
    print("  " + "─"*40)

    src = input("  Source folder path (Enter = current dir): ").strip() or os.getcwd()
    if not os.path.isdir(src):
        print(f"  ❌  Folder not found: {src}")
        return

    dest = os.path.join(src, "JPG_Images")
    os.makedirs(dest, exist_ok=True)

    images = [f for f in os.listdir(src)
              if os.path.isfile(os.path.join(src, f))
              and f.lower().endswith((".jpg", ".jpeg"))]

    if not images:
        print("  ⚠️  No .jpg/.jpeg files found.")
        return

    moved = skipped = 0
    for fname in images:
        s = os.path.join(src,  fname)
        d = os.path.join(dest, fname)
        if os.path.exists(d):               # avoid overwrite
            base, ext = os.path.splitext(fname)
            d = os.path.join(dest, f"{base}_{int(datetime.now().timestamp())}{ext}")
        shutil.move(s, d)
        print(f"  ✅  Moved → {fname}")
        log(f"MOVED  {s} → {d}")
        moved += 1

    print(f"\n  Done! {moved} file(s) moved to '{dest}'")
    log(f"SUMMARY move_jpg: {moved} moved, {skipped} skipped")


# ══════════════════════════════════════════════════════════════
#  AUTOMATION 2 ── Extract email addresses from a .txt file
# ══════════════════════════════════════════════════════════════
def extract_emails():
    print("\n  📧  AUTOMATION 2 — Extract Emails from .txt")
    print("  " + "─"*40)

    # Create a demo file if user has none
    demo = "sample_input.txt"
    if not os.path.exists(demo):
        with open(demo, "w") as f:
            f.write(
                "Contact us at support@codealpha.tech\n"
                "Business: services@codealpha.tech, services.codealpha@gmail.com\n"
                "Students: john.doe@university.edu | jane_99@college.ac.in\n"
                "Broken: @@broken, noatsign.com, @noleft\n"
                "Admin: admin.ops+filter@company.org\n"
            )
        print(f"  ℹ️   Demo file created: '{demo}'")

    src = input(f"  Input .txt file (Enter = '{demo}'): ").strip() or demo
    if not os.path.isfile(src):
        print(f"  ❌  File not found: {src}")
        return

    with open(src, encoding="utf-8", errors="ignore") as f:
        text = f.read()

    pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
    found   = re.findall(pattern, text)
    unique  = list(dict.fromkeys(found))   # deduplicate, preserve order

    if not unique:
        print("  ⚠️  No email addresses found.")
        return

    out = "extracted_emails.txt"
    with open(out, "w") as f:
        f.write(f"Source : {src}\n")
        f.write(f"Date   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total  : {len(unique)}\n")
        f.write("=" * 40 + "\n")
        for e in unique:
            f.write(e + "\n")

    print(f"\n  Found {len(unique)} unique email(s):")
    for e in unique:
        print(f"     • {e}")
    print(f"\n  ✅  Saved to '{out}'")
    log(f"EMAILS  extracted {len(unique)} from {src} → {out}")


# ══════════════════════════════════════════════════════════════
#  AUTOMATION 3 ── Scrape webpage <title> and save
# ══════════════════════════════════════════════════════════════
class _TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title   = ""
        self._active = False

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self._active = True

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self._active = False

    def handle_data(self, data):
        if self._active:
            self.title += data

def scrape_title():
    print("\n  🌐  AUTOMATION 3 — Scrape Webpage Title")
    print("  " + "─"*40)

    url = input("  Enter URL (Enter = https://www.python.org): ").strip()
    if not url:
        url = "https://www.python.org"
    if not url.startswith("http"):
        url = "https://" + url

    print(f"\n  🔍  Fetching: {url} …")
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="ignore")

        parser = _TitleParser()
        parser.feed(html)
        title = parser.title.strip() or "(no title found)"

        print(f"  📌  Title : {title}")

        out = "scraped_titles.txt"
        with open(out, "a") as f:
            f.write(f"URL   : {url}\n")
            f.write(f"Title : {title}\n")
            f.write(f"Time  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("-" * 50 + "\n")

        print(f"  ✅  Appended to '{out}'")
        log(f"SCRAPE  {url} → '{title}'")

    except URLError as e:
        print(f"  ❌  Network error: {e.reason}")
    except Exception as e:
        print(f"  ❌  Error: {e}")


# ══════════════════════════════════════════════════════════════
#  MAIN MENU
# ══════════════════════════════════════════════════════════════
def main():
    MENU = """
  ╔══════════════════════════════════════╗
  ║   🤖  TASK AUTOMATION SCRIPTS 🤖    ║
  ╠══════════════════════════════════════╣
  ║  1. Move all JPG files to a folder   ║
  ║  2. Extract emails from a .txt file  ║
  ║  3. Scrape webpage title & save      ║
  ║  4. View automation log              ║
  ║  5. Exit                             ║
  ╚══════════════════════════════════════╝"""

    while True:
        print(MENU)
        ch = input("  Choose (1-5): ").strip()
        if   ch == "1": move_jpg_files()
        elif ch == "2": extract_emails()
        elif ch == "3": scrape_title()
        elif ch == "4":
            if os.path.exists(LOG_FILE):
                print("\n" + open(LOG_FILE).read())
            else:
                print("  ℹ️   No log yet.")
        elif ch == "5":
            print("\n  👋  Goodbye!\n")
            break
        else:
            print("  ⚠️  Enter 1-5.")

if __name__ == "__main__":
    main()
