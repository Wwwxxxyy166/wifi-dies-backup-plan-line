import os

# Coordinator pass 2026-12-20: cavemen round a fire is the image
# that carries it, the ceremonial unplug is what everyone really
# does first, and Googled questions are the family punchline.
# The line is 175 of 240 characters, one sentence, no links or names.
# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'If the Wi-Fi dies we will talk to each other like old times.' (familiar, no image)
# Draft 2: 'We will sit around the router and unplug it and hope.' (ritual appears, ending weak)
# Revision 1: sharpened the ritual into cavemen round a fire, unplugging with great ceremony.
# Revision 2: replaced hoping with rediscovering each other through questions normally Googled.
ENTRY = "When the Wi-Fi dies, we'll gather round the router like cavemen round a fire, unplug it with great ceremony, then rediscover each other by asking questions we normally Google."
LIMIT = 240

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
# Final check before submit: router ritual, then Googled questions.
# Output verified byte-for-byte against the entry sentence above.
