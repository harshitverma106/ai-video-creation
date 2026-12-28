
import os
import imageio.v2 as imageio
import numpy as np
from PIL import Image

INPUT_FOLDER = "input_images"
OUTPUT_FILE = "output_video.mp4"

def create_video():
    if not os.path.exists(INPUT_FOLDER):
        print("Please create an input_images folder.")
        return

    files = sorted([
        f for f in os.listdir(INPUT_FOLDER)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ])

    if not files:
        print("Please add images to input_images.")
        return

    with imageio.get_writer(
        OUTPUT_FILE, fps=24, codec="libx264"
    ) as writer:
        for filename in files:
            path = os.path.join(INPUT_FOLDER, filename)
            frame = Image.open(path).convert("RGB")
            frame = frame.resize((1280, 720))
            frame = np.array(frame)

            for _ in range(72):
                writer.append_data(frame)

    print("Video created:", OUTPUT_FILE)

if __name__ == "__main__":
    create_video()
