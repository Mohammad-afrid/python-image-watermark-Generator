import os
from PIL import Image, ImageDraw, ImageFont

input_folder = "input_images"
output_folder = "output_images"

watermark_text = "© Afrid"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith((".png", ".jpg", ".jpeg")):

        image_path = os.path.join(input_folder, filename)
        image = Image.open(image_path)

        draw = ImageDraw.Draw(image)

        width, height = image.size
        font = ImageFont.load_default()

        x = width - 100
        y = height - 30

        draw.text((x, y), watermark_text, fill="white", font=font)

        output_path = os.path.join(output_folder, filename)
        image.save(output_path)

        print(f"{filename} watermarked successfully!")

print("All images processed successfully!")