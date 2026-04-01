import glob
from PIL import Image

def get_sizes(pattern):
    files = sorted(glob.glob(pattern))
    for f in files:
        with Image.open(f) as img:
            print(f"{f.split('/')[-1]}: {img.size}")

print("--- CDFs ---")
get_sizes("figure6_*_v4_A.png")
print("--- Boxplots ---")
get_sizes("Figure6_*.png")
