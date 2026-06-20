from PIL import Image, ImageDraw
import os

os.makedirs("input_images", exist_ok=True)

for i in range(1, 4):
    img = Image.new("RGB", (800, 600), color=(100, 150, 200))
    draw = ImageDraw.Draw(img)
    draw.text((300, 280), f"Sample Image {i}", fill="white")
    img.save(f"input_images/sample{i}.png")

print("Sample images created successfully!")