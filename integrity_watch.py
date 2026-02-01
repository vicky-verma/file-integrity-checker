import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            sha256.update(data)

    return sha256.hexdigest()


def main():
    file_name = "target.txt"
    hash_file = "baseline.hash"

    if not os.path.exists(hash_file):
        print("[+] No baseline found. Creating baseline hash...")
        original_hash = calculate_hash(file_name)

        with open(hash_file, "w") as f:
            f.write(original_hash)

        print("[+] Baseline hash saved.")
        return

    print("[*] Checking file integrity...")
    current_hash = calculate_hash(file_name)

    with open(hash_file, "r") as f:
        saved_hash = f.read().strip()

    if current_hash == saved_hash:
        print("[SAFE] File integrity intact. No changes detected.")
    else:
        print("[ALERT] File has been modified!")
        print("Old Hash:", saved_hash)
        print("New Hash:", current_hash)


if __name__ == "__main__":
    main()
