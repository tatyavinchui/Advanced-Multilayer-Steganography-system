from PIL import Image, ImageFile
import numpy as np

# Allow truncated images (prevents crash)
ImageFile.LOAD_TRUNCATED_IMAGES = True

# 16-bit end marker
END_MARKER = "1111111111111110"


# ================= ENCODE IMAGE =================

def encode_image(cover_path, data, output_path):
    img = Image.open(cover_path)
    arr = np.array(img, dtype=np.uint8)
    flat = arr.flatten()

    # Convert bytes to binary
    binary_data = ''.join(format(b, '08b') for b in data)
    binary_data += END_MARKER

    if len(binary_data) > len(flat):
        raise ValueError("Data too large for this image!")

    # Modify LSB
    for i in range(len(binary_data)):
        flat[i] = (flat[i] & 254) | int(binary_data[i])

    # Reshape and save
    new_img = flat.reshape(arr.shape)
    Image.fromarray(new_img).save(output_path)


# ================= DECODE IMAGE =================

def decode_image(image_path):
    img = Image.open(image_path)
    arr = np.array(img, dtype=np.uint8)
    flat = arr.flatten()

    # Extract LSBs
    binary_data = ''.join(str(pixel & 1) for pixel in flat)

    # Find marker
    end_index = binary_data.find(END_MARKER)

    if end_index == -1:
        return b""

    binary_data = binary_data[:end_index]

    # Convert binary back to bytes
    bytes_data = bytearray()

    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i+8]
        if len(byte) == 8:
            bytes_data.append(int(byte, 2))

    return bytes(bytes_data)


# ================= IMAGE INSIDE IMAGE =================

def hide_image_inside_image(outer_img, inner_img, output):
    with open(inner_img, "rb") as f:
        data = f.read()

    encode_image(outer_img, data, output)


def extract_image_from_image(stego_path, output_path):
    data = decode_image(stego_path)

    if not data:
        raise ValueError("No hidden image found!")

    with open(output_path, "wb") as f:
        f.write(data)