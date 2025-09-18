import  hashlib

from ecdsa import SigningKey, SECP256k1, VerifyingKey, BadSignatureError

"""
Note: 
VK = Verifyin key 
"""
def new_keypair():
    sk = SigningKey.generate(curve=SECP256k1)
    vk = sk.get_verifying_key()
    return sk, vk

def sign_message(sk: SigningKey, message: bytes):
    return sk.sign(message).hex()

def verify_message(vk: VerifyingKey, message: bytes, signature_hex: str):
    sig = bytes.fromhex(signature_hex)
    try:
        return vk.verify(sig, message)
    except BadSignatureError:
        return False

def vk_to_address(vk: VerifyingKey):
    pk = vk.to_string()
    return hashlib.sha256(pk).hexdigest()
