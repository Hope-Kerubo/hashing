import cv2
import numpy as np
import hashlib
import os
import json

def extract_features(image_path):
    # Loading fingerprint
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError(f"Image not found: {image_path}")

    # Resize
    resized = cv2.resize(image, (64, 64))

    # Edge detection
    edges = cv2.Canny(resized, 100, 200)

    # Feature vector
    feature_vector = edges.flatten()

    # Binary conversion
    binary_features = np.where(feature_vector > 0, 1, 0)

    return binary_features

def hash_features(binary_features):
    feature_string = ''.join(map(str, binary_features.tolist()))
    hash_object = hashlib.sha256(feature_string.encode())
    return hash_object.hexdigest()

def load_all_hashes():
    if not os.path.exists(HASH_FILE):
        return {}
    with open(HASH_FILE, 'r') as f:
        return json.load(f)

def save_user_hash(username, hashed_value):
    data = load_all_hashes()
    data[username] = hashed_value
    with open(HASH_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def enroll(username, image_path):
    print(f"[*] Enrolling user: {username}")
    features = extract_features(image_path)
    hashed = hash_features(features)
    save_user_hash(username, hashed)
    print("[+] Hash stored in hashes.json.")
    print(f"Username: {username}, Hash: {hashed}")
    
HASH_FILE = 'hashes.json'

if __name__ == "__main__":
    username = "user1"
    image_path = "sample.png" 
    



def evaluate_system(enrolled_image, genuine_samples, impostor_samples):
    print("\n[*] Evaluating System...")
    
    enrolled_features = extract_features(enrolled_image)
    enrolled_hash = hash_features(enrolled_features)

    TP = FP = TN = FN = 0

    print("\n[+] Testing genuine samples:")
    for sample in genuine_samples:
        try:
            features = extract_features(sample)
            hashed = hash_features(features)
            if hashed == enrolled_hash:
                TP += 1
                print(f"✅ {sample} → True Positive")
            else:
                FN += 1
                print(f"❌ {sample} → False Negative")
        except Exception as e:
            print(f"[!] Skipping {sample} due to error: {e}")

    print("\n[+] Testing impostor samples:")
    for sample in impostor_samples:
        try:
            features = extract_features(sample)
            hashed = hash_features(features)
            if hashed == enrolled_hash:
                FP += 1
                print(f"❌ {sample} → False Positive")
            else:
                TN += 1
                print(f"✅ {sample} → True Negative")
        except Exception as e:
            print(f"[!] Skipping {sample} due to error: {e}")

    total_genuine = TP + FN
    total_impostor = FP + TN

    FNR = (FN / total_genuine * 100) if total_genuine else 0
    FPR = (FP / total_impostor * 100) if total_impostor else 0

    print("\n--- 📊 Evaluation Results ---")
    print(f"True Positives (TP): {TP}")
    print(f"False Negatives (FN): {FN}")
    print(f"False Positives (FP): {FP}")
    print(f"True Negatives (TN): {TN}")
    print(f"False Negative Rate (FNR): {FNR:.2f}%")
    print(f"False Positive Rate (FPR): {FPR:.2f}%")



# Evaluate with multiple samples
genuine_samples = ['sample.png', 'sample.jpg']
impostor_samples = ['impostor1.png', 'impostor2.png', 'impostor3.png']

evaluate_system('sample.png', genuine_samples, impostor_samples)

def authenticate(username, image_path):
    print(f"[*] Authenticating user: {username}")
    all_hashes = load_all_hashes()

    if username not in all_hashes:
        print("[!] User not found. Please enroll first.")
        return

    stored_hash = all_hashes[username]
    features = extract_features(image_path)
    hashed = hash_features(features)

    if hashed == stored_hash:
        print("[✅] Authentication successful.")
    else:
        print("[❌] Authentication failed.")
        
        

enroll(username, image_path) 

authenticate(username,'sample.jpg')
