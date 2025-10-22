import streamlit as st
from steg_crypto import generate_key, encrypt_message, decrypt_message, hide_data_in_image, extract_data_from_image
import base64
import os

st.title("🔐 Steganography with Cryptography")

menu = ["Encrypt & Hide", "Extract & Decrypt"]
choice = st.sidebar.selectbox("Choose Operation", menu)

if choice == "Encrypt & Hide":
    st.header("🔒 Encrypt a Message and Hide it in an Image")

    message = st.text_area("Enter your secret message:")
    image_file = st.file_uploader("Upload an image (PNG or JPG):", type=["png", "jpg", "jpeg"])

    if st.button("Encrypt & Hide"):
        if message and image_file:
            key = generate_key()
            st.success("Encryption Key Generated! Keep it safe.")
            st.code(key.decode(), language="text")

            # Encrypt message
            encrypted = encrypt_message(message, key)

            # Save uploaded image temporarily
            input_path = "input_img.png"
            with open(input_path, "wb") as f:
                f.write(image_file.read())

            output_path = "encoded_img.png"
            hide_data_in_image(input_path, encrypted, output_path)
            st.success(f"Data hidden successfully inside {output_path}")

            with open(output_path, "rb") as file:
                btn = st.download_button(
                    label="Download Encoded Image",
                    data=file,
                    file_name="encoded_img.png",
                    mime="image/png"
                )
        else:
            st.warning("Please provide both a message and an image.")

elif choice == "Extract & Decrypt":
    st.header("🕵️‍♀️ Extract and Decrypt Message")

    image_file = st.file_uploader("Upload the encoded image:", type=["png", "jpg", "jpeg"])
    key_input = st.text_area("Enter your encryption key:")

    if st.button("Extract & Decrypt"):
        if image_file and key_input:
            input_path = "encoded_img.png"
            with open(input_path, "wb") as f:
                f.write(image_file.read())

            # Ask approximate data size
            st.info("Trying to extract message (approx 200 bytes)...")
            encrypted_data = extract_data_from_image(input_path, 200)
            try:
                decrypted = decrypt_message(encrypted_data, key_input.encode())
                st.success("Message Decrypted Successfully!")
                st.write("**Secret Message:** ", decrypted)
            except Exception as e:
                st.error("Decryption failed. Wrong key or corrupted image.")
        else:
            st.warning("Please upload image and enter key.")
