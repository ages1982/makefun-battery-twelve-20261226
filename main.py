"""Write the entry text."""
import os

TEXT = "I gave you 12% as a warning, not a budget — then you opened the camera, the maps, and your ex's profile."
assert 1 <= len(TEXT) <= 140

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
