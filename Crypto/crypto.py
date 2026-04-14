from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import hashlib

def generate_aes_key():
    return get_random_bytes(16)

def encrypt_data(data, key):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)
    return cipher.nonce + tag + ciphertext

def decrypt_data(enc_data, key):
    nonce = enc_data[:16]
    tag = enc_data[16:32]
    ciphertext = enc_data[32:]
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)

def sha256_hash(data):
    return hashlib.sha256(data).hexdigest()

def generate_rsa_keys():
    key = RSA.generate(2048)
    return key, key.publickey()

def sign_data(data, private_key):
    h = SHA256.new(data)
    return pkcs1_15.new(private_key).sign(h)

def verify_signature(data, signature, public_key):
    h = SHA256.new(data)
    try:
        pkcs1_15.new(public_key).verify(h, signature)
        return True
    except:
        return False