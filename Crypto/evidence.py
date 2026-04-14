import os
from crypto import *
from Crypto.PublicKey import RSA
from log import write_log

def store_file(filepath):
    key = generate_aes_key()
    private_key, public_key = generate_rsa_keys()

    with open(filepath, "rb") as f:
        data = f.read()

    encrypted = encrypt_data(data, key)
    hash_val = sha256_hash(data)
    signature = sign_data(data, private_key)

    filename = os.path.basename(filepath)
    write_log(f"{filename} uploaded")
    # store encrypted file
    with open("storage/" + filename + ".enc", "wb") as f:
        f.write(encrypted)

    # store hash
    with open("storage/" + filename + ".hash", "w") as f:
        f.write(hash_val)

    # store signature
    with open("storage/" + filename + ".sig", "wb") as f:
        f.write(signature)

    # store keys
    with open("storage/aes.key", "wb") as f:
        f.write(key)

    with open("storage/pub.key", "wb") as f:
        f.write(public_key.export_key())

    return filename


def verify_file(filename):
    try:
        with open("storage/aes.key", "rb") as f:
            key = f.read()

        with open("storage/pub.key", "rb") as f:
            public_key = RSA.import_key(f.read())

        with open("storage/" + filename + ".enc", "rb") as f:
            enc = f.read()

        decrypted = decrypt_data(enc, key)

    except:
        return False  # tampered at encryption level

    new_hash = sha256_hash(decrypted)

    with open("storage/" + filename + ".hash", "r") as f:
        old_hash = f.read()

    with open("storage/" + filename + ".sig", "rb") as f:
        signature = f.read()

    hash_ok = (new_hash == old_hash)
    sign_ok = verify_signature(decrypted, signature, public_key)

    if hash_ok and sign_ok:
        write_log(f"{filename} verified SAFE")
        return True
    else:
        write_log(f"{filename} TAMPERED")
        return False