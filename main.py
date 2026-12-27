"""The Second Helping, No. 42: leftovers reborn under a cloche dome."""
from pathlib import Path
import shutil

src = Path(__file__).with_name("entry.png")
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out)
