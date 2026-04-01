import os
from PIL import Image, ImageChops, ImageDraw, ImageFont

class TrackedImage:
    def __init__(self, img, labels=None):
        self.img = img
        self.labels = labels or []
        
    @property
    def size(self):
        return self.img.size
        
    @property
    def mode(self):
        return self.img.mode

def autocrop(img_or_seq, padding=20):
    if not isinstance(img_or_seq, TrackedImage):
        img_or_seq = TrackedImage(img_or_seq)
        
    img = img_or_seq.img
    labels = img_or_seq.labels
    
    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        alpha = img.convert('RGBA').split()[-1]
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        bg.paste(img, mask=alpha)
        img = bg.convert('RGB')
    else:
        img = img.convert('RGB')

    bg = Image.new(img.mode, img.size, (255, 255, 255))
    diff = ImageChops.difference(img, bg)
    diff = ImageChops.add(diff, diff, 2.0, -100)
    bbox = diff.getbbox()
    if bbox:
        b = (max(0, bbox[0]-padding), max(0, bbox[1]-padding),
             min(img.size[0], bbox[2]+padding), min(img.size[1], bbox[3]+padding))
        new_img = img.crop(b)
        new_labels = [(t, x - b[0], y - b[1]) for t, x, y in labels]
        return TrackedImage(new_img, new_labels)
    return TrackedImage(img, labels)

def resize_to_width(im1, target_width):
    w, h = im1.size
    ratio = target_width / float(w)
    target_height = int(h * ratio)
    new_img = im1.img.resize((target_width, target_height), Image.Resampling.LANCZOS)
    
    new_labels = [(t, int(x * ratio), int(y * ratio)) for t, x, y in im1.labels]
    return TrackedImage(new_img, new_labels)

def hconcat(im1, im2, padding=50):
    w1, h1 = im1.size
    w2, h2 = im2.size
    dst = Image.new('RGB', (w1 + w2 + padding, max(h1, h2)), (255, 255, 255))
    
    y1 = (dst.size[1] - h1) // 2
    y2 = (dst.size[1] - h2) // 2
    
    dst.paste(im1.img, (0, y1))
    dst.paste(im2.img, (w1 + padding, y2))
    
    new_labels = []
    for t, x, y in im1.labels:
        new_labels.append((t, x, y + y1))
    for t, x, y in im2.labels:
        new_labels.append((t, x + w1 + padding, y + y2))
        
    return TrackedImage(dst, new_labels)

def vconcat(im1, im2, padding=50, align="left"):
    w1, h1 = im1.size
    w2, h2 = im2.size
    dst = Image.new('RGB', (max(w1, w2), h1 + h2 + padding), (255, 255, 255))
    
    x1, x2 = 0, 0
    if align == "center":
        x1 = (dst.size[0] - w1) // 2
        x2 = (dst.size[0] - w2) // 2
        
    dst.paste(im1.img, (x1, 0))
    dst.paste(im2.img, (x2, h1 + padding))
    
    new_labels = []
    for t, x, y in im1.labels:
        new_labels.append((t, x + x1, y))
    for t, x, y in im2.labels:
        new_labels.append((t, x + x2, y + h1 + padding))
        
    return TrackedImage(dst, new_labels)

def load_with_label(path, label_text):
    img = Image.open(path)
    # Give a tiny inward margin based on original canvas
    return TrackedImage(img, [(label_text, 150, 150)])

print("Assembling top row (CDFs)...")
cdf_prem = hconcat(autocrop(load_with_label("Figure6_cdf_market_gap_2050_R_v4.png", "A")),
                   autocrop(load_with_label("Figure6_cdf_market_gap_2100_R_v4.png", "B")), padding=150)
cdf_kcal = hconcat(autocrop(load_with_label("Figure6_kcal_cdf_2050_R_v4.png", "C")),
                   autocrop(load_with_label("Figure6_kcal_cdf_2100_R_v4.png", "D")), padding=150)
cdf_matrix = vconcat(cdf_prem, cdf_kcal, padding=200)

print("Assembling bottom row (Bar charts)...")
bar_charts = hconcat(autocrop(load_with_label("../优化图9/Fig6_new_bar_A.png", "E")),
                     autocrop(load_with_label("../优化图9/Fig6_new_bar_C.png", "F")), padding=300)

# Scale bar charts to match cdf_matrix width
bar_charts = resize_to_width(bar_charts, cdf_matrix.size[0])

print("Assembling legends...")
leg_ssp = autocrop(TrackedImage(Image.open("Master_Legend_SSPs.png")))

target_leg_ssp_w = int(cdf_matrix.size[0] * 0.95)

if leg_ssp.size[0] < target_leg_ssp_w:
    leg_ssp = resize_to_width(leg_ssp, target_leg_ssp_w)
elif leg_ssp.size[0] > target_leg_ssp_w:
    leg_ssp = resize_to_width(leg_ssp, target_leg_ssp_w)

bar_legend = autocrop(TrackedImage(Image.open("../优化图9/Fig6_new_bar_legend.png")))
target_bar_leg_w = int(cdf_matrix.size[0] * 0.95)
if bar_legend.size[0] != target_bar_leg_w:
    bar_legend = resize_to_width(bar_legend, target_bar_leg_w)
bar_charts_with_leg = vconcat(bar_charts, bar_legend, padding=50, align="center")

print("Stitching all pieces...")
grid_with_ssp = vconcat(cdf_matrix, leg_ssp, padding=120, align="center")
final_tracked = vconcat(grid_with_ssp, bar_charts_with_leg, padding=300, align="center")

final_img = final_tracked.img
bg = Image.new('RGB', (final_img.size[0] + 500, final_img.size[1] + 500), (255, 255, 255))
bg.paste(final_img, (250, 250))

print("Drawing panel labels (A-L)...")
draw = ImageDraw.Draw(bg)
try:
    font = ImageFont.truetype("LiberationSans-Bold.ttf", 100)
except:
    font = None

for text, x, y in final_tracked.labels:
    # Adding global padding offset (250) 
    label_x = x + 250 - 50
    label_y = y + 250 - 100
    
    if font:
        draw.text((label_x, label_y), text, fill="black", font=font)
    else:
        # Fallback if no font, though we know it will work on this machine
        draw.text((label_x, label_y), text, fill="black")

out_path_png = "Figure6_Final_NSP_HighRes.png"
out_path_pdf = "Figure6_Final_NSP_HighRes.pdf"
bg.save(out_path_png, format="PNG")
bg.save(out_path_pdf, format="PDF", resolution=400)
print(f"Absolutely perfect! Saved to {out_path_png} and {out_path_pdf}")
