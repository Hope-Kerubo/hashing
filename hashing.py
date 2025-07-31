import cv2
import numpy as np
import hashlib
import os

def extract_features(image_path):
    #Loading fingerprint
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError("Image not found or unreadable.")

    #Resize
    resized = cv2.resize(image, (64, 64))  # Normalize size

    #Enhance edges 
    edges = cv2.Canny(resized, 100, 200)
    # feature vector
    feature_vector = edges.flatten()

    #to binary
    binary_features = np.where(feature_vector > 0, 1, 0)

    return binary_features

def hash_features(binary_features):
    #to string
    feature_string = ''.join(map(str, binary_features.tolist()))
    #SHA-256
    hash_object = hashlib.sha256(feature_string.encode())
    return hash_object.hexdigest()

def save_hash(hash_value, filename='stored_hash.txt'):
    with open(filename, 'w') as file:
        file.write(hash_value)

def load_hash(filename='stored_hash.txt'):
    if not os.path.exists(filename):
        return None
    with open(filename, 'r') as file:
        return file.read()

def enroll(image_path):
    print("[*] Enrolling new fingerprint...")
    features = extract_features(image_path)
    hashed = hash_features(features)
    save_hash(hashed)
    print("[+] Biometric hash stored successfully.")
    print("Stored Hash:", hashed)

def authenticate(image_path):
    print("[*] Authenticating...")
    stored_hash = load_hash()
    if stored_hash is None:
        print("[!] No stored hash found. Please enroll first.")
        return

    features = extract_features(image_path)
    hashed = hash_features(features)

    if hashed == stored_hash:
        print("[✅] Authentication successful.")
    else:
        print("[❌] Authentication failed.")

#test
image_path = 'sample.png'
enroll(image_path)

#Auth
auth_image= 'test.png'
authenticate(auth_image)
