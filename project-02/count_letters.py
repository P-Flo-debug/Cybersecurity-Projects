"""Counts copies of the donation letter in the Kenneth Lay .pst file.
Setup: pip install libpff-python
Run:   python count_letters.py Kenneth_lay.pst"""
import sys, re, pypff
PHRASE = "donate the millions of dollars you made"
total, hits = 0, []
def walk(folder, path=""):
    global total
    for i in range(folder.number_of_sub_messages):
        m = folder.get_sub_message(i); total += 1
        body = m.plain_text_body or b""
        if isinstance(body, bytes): body = body.decode("utf-8", "replace")
        if PHRASE in re.sub(r"\s+", " ", body):
            hits.append((m.client_submit_time or m.delivery_time, path, (m.sender_name or "").lower()))
    for i in range(folder.number_of_sub_folders):
        s = folder.get_sub_folder(i); walk(s, path + "/" + (s.name or "?"))
f = pypff.file(); f.open(sys.argv[1]); walk(f.root_folder)
print("Total messages:", total)
print("Matching letters:", len(hits), "| sender names:", len({h[2] for h in hits}))
print("First and last (UTC):", min(h[0] for h in hits), "to", max(h[0] for h in hits))
print("Folders:", {h[1].split("/")[-1] for h in hits})
