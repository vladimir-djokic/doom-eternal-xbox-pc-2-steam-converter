#!/usr/bin/env python3
"""Test decryption with the provided Steam ID."""

import sys
import hashlib
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

if len(sys.argv) < 2:
    print("Usage: python test_decrypt_with_steam_id.py <steam_id> [filename]")
    print("\nExample:")
    print("  python test_decrypt_with_steam_id.py 76561198012345678")
    print("  python test_decrypt_with_steam_id.py 76561198012345678 game.details")
    sys.exit(1)

steam_id = sys.argv[1]
filename = sys.argv[2] if len(sys.argv) >= 3 else 'game.details'

# Derive key
aad = f'{steam_id}MANCUBUS{filename}'
aad_bytes = aad.encode('utf-8')
key = hashlib.sha256(aad_bytes).digest()[:16]

print(f"Testing decryption with Steam ID: {steam_id}")
print(f"AAD: {aad}")
print(f"Key (hex): {key.hex()}")

# Read encrypted file
encrypted_path = Path(r'C:\Projects\doom-eternal\steam\GAME-AUTOSAVE0\game.details')
with open(encrypted_path, 'rb') as f:
    encrypted = f.read()

print(f"\nEncrypted file size: {len(encrypted)} bytes")

# Extract nonce and ciphertext
nonce = encrypted[:12]
ciphertext_and_tag = encrypted[12:]

print(f"Nonce (12 bytes): {nonce.hex()}")
print(f"Ciphertext + Tag: {len(ciphertext_and_tag)} bytes")

# Try to decrypt
try:
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext_and_tag, aad_bytes)
    
    print("\n" + "="*60)
    print("DECRYPTION SUCCESSFUL!")
    print("="*60)
    print(f"Plaintext size: {len(plaintext)} bytes")
    print(f"\nFirst 200 bytes:")
    print(plaintext[:200].decode('utf-8', errors='ignore'))
    
    if b'checksum=' in plaintext:
        print("\n[VERIFIED] Found 'checksum=' - correct decryption!")
        
        # Save decrypted plaintext
        with open('decrypted_game_details.txt', 'wb') as f:
            f.write(plaintext)
        print(f"Saved decrypted plaintext to: decrypted_game_details.txt")
        
except Exception as e:
    print(f"\nDecryption FAILED: {e}")
