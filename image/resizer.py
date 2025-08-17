import os
from PIL import Image


INPUT_FOLDER = "input_image"
OUTPUT_FOLDER = "output_image"

NEW_WIDTH = 800
NEW_HEIGHT = 600

def resize_images():

    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)


    for filename in os.listdir(INPUT_FOLDER):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif")):
            img_path = os.path.join(INPUT_FOLDER, filename)
            img = Image.open(img_path)

 
            img_resized = img.resize((NEW_WIDTH, NEW_HEIGHT))

        
            save_path = os.path.join(OUTPUT_FOLDER, filename)
            img_resized.save(save_path)

            print(f"Resized and saved: {save_path}")

if __name__ == "__main__":
    resize_images()
    print(" All images resized successfully!")
