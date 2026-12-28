import os, re

path = "libs/hbb_common/src/config.rs"
server = os.environ["RENDEZVOUS_SERVER"].strip()
key = os.environ["RS_PUB_KEY"].strip()
assert server and key, "RENDEZVOUS_SERVER or RS_PUB_KEY is empty"

with open(path, "r", encoding="utf-8") as f:
    text = f.read()

text, n1 = re.subn(
    r'pub const RENDEZVOUS_SERVERS:\s*&\[&str\]\s*=\s*&\[[^\]]*\];',
    f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{server}"];',
    text,
)
text, n2 = re.subn(
    r'pub const RS_PUB_KEY:\s*&\'static str\s*=\s*"[^"]*";',
    f'pub const RS_PUB_KEY: &\'static str = "{key}";',
    text,
)
assert n1 == 1 and n2 == 1, f"Patch failed: RENDEZVOUS_SERVERS={n1}, RS_PUB_KEY={n2}"

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Patched config.rs successfully")
