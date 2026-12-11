"""Entry for make.fun: One Line for 2027: Bitcoin and AI.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'By the end of 2027, I expect Bitcoin to trade above $150,000 as AI agents routinely settle small payments in BTC — though a sharp AI-driven sell-off could still cut it in half first.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, limit 200"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
