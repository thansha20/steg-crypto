from cryptography.fernet import Fernet
from PIL import Image
import numpy as np

# ---------- Encryption & Decryption ----------
def generate_key():
    key = Fernet.generate_key()
    return key

def encrypt_message(message, key):
    fernet = Fernet(key)
    encrypted = fernet.encrypt(message.encode())
    return encrypted

def decrypt_message(encrypted_message, key):
    fernet = Fernet(key)
    decrypted = fernet.decrypt(encrypted_message).decode()
    return decrypted


# ---------- Steganography (Hide & Extract) ----------
def hide_data_in_image(image_path, data, output_path):
    img = Image.open(image_path).convert("RGB")   # Ensure 3-channel RGB
    arr = np.array(img, dtype=np.uint8)           # Ensure uint8 type

    # Convert bytes to binary
    binary_data = ''.join(format(byte, '08b') for byte in data)
    data_len = len(binary_data)
    flat = arr.flatten().astype(np.uint8)         # Flatten safely

    if data_len > len(flat):
        raise ValueError("Data is too large to hide in this image!")

    # Embed bits safely
    for i in range(data_len):
        flat[i] = (flat[i] & 0xFE) | int(binary_data[i])

    arr = flat.reshape(arr.shape)
    encoded_img = Image.fromarray(arr)
    encoded_img.save(output_path)
    return output_path



def extract_data_from_image(image_path, data_length):
    img = Image.open(image_path)
    arr = np.array(img).flatten()
    bits = [str(arr[i] & 1) for i in range(data_length * 8)]
    binary_data = ''.join(bits)
    data = int(binary_data, 2).to_bytes(data_length, byteorder='big')
    return data
