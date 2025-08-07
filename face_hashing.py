import face_recognition
import cv2
import hashlib
import numpy as np

# Storage for enrolled face hash
enrolled_face_hash = None

# === Load and Encode Face ===
def encode_face(image_path):
    image = face_recognition.load_image_file(image_path)
    face_encodings = face_recognition.face_encodings(image)

    if not face_encodings:
        raise ValueError("No face found in the image.")

    # Use first detected face
    return face_encodings[0]

# === Hash the Face Encoding ===
def hash_encoding(encoding):
    # Convert encoding (float32 array) to bytes
    encoding_bytes = encoding.tobytes()
    return hashlib.sha256(encoding_bytes).hexdigest()

# === Enroll a Face ===
def enroll(image_path):
    global enrolled_face_hash
    encoding = encode_face(image_path)
    enrolled_face_hash = hash_encoding(encoding)
    print("Face enrolled successfully.")

# === Authenticate a Face ===
def authenticate(image_path):
    if enrolled_face_hash is None:
        print("No enrolled face found.")
        return False

    try:
        encoding = encode_face(image_path)
    except ValueError as e:
        print(e)
        return False

    hash_to_check = hash_encoding(encoding)

    if hash_to_check == enrolled_face_hash:
        print("Face authentication successful.")
        return True
    else:
        print("Face authentication failed.")
        return False
