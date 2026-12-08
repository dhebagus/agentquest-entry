import os

ENTRY = "Add a '7-Day Streak' badge that only mints after 7 straight daily check-ins and pins a live flame counter on every profile, because a streak you can watch - and lose - is the one reason people open the app again tomorrow."

assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of gate 1-240"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
