import os

text = (
    "Penguin, buy our carved krill-shaped ice: it keeps your catch fresh, "
    "impresses the rookery, and gives chicks safe hunting practice. Includes "
    "a seal decoy—the only seal guaranteed to stay put."
)

while len(text) > 199:
    text = text[:-1]
assert 1 <= len(text) <= 199

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(text)
