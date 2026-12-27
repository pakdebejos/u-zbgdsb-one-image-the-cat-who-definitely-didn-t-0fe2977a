"""Cat sofa image variant A (chosen): ginger cat, innocent stare, shredded beige sofa. Copies the shipped image out byte for byte (pure stdlib only, no network)."""
import os
import shutil

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(output_dir, "entry.png"))

if __name__ == "__main__":
    main()
