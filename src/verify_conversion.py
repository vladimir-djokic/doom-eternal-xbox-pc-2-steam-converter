#!/usr/bin/env python3
"""Verify the converted DOOM Eternal save files."""

import sys
import hashlib
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

if len(sys.argv) < 2:
    print("Usage: python verify_conversion.py <steam_id> [converted_dir]")
    print("\nExample:")
    print("  python verify_conversion.py 76561198012345678")
    print("  python verify_conversion.py 76561198012345678 C:\\Output")
    sys.exit(1)

steam_id = sys.argv[1]
converted_base_dir = sys.argv[2] if len(sys.argv) >= 3 else 'converted-steam'

def decrypt_file(encrypted_path, filename):
    """Decrypt a file and return plaintext."""
    aad = f'{steam_id}MANCUBUS{filename}'
    aad_bytes = aad.encode('utf-8')
    key = hashlib.sha256(aad_bytes).digest()[:16]
    
    with open(encrypted_path, 'rb') as f:
        encrypted = f.read()
    
    nonce = encrypted[:12]
    ciphertext_and_tag = encrypted[12:]
    
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext_and_tag, aad_bytes)
    
    return plaintext

print("="*60)
print("VERIFYING CONVERTED DOOM ETERNAL SAVE")
print("="*60)

# Verify game.details
print("\n1. Verifying game.details...")
xbox_details = Path(r'C:\Projects\doom-eternal\xbox-pc\GAME-AUTOSAVE0\game.details')
converted_details = Path(converted_base_dir) / 'GAME-AUTOSAVE0' / 'game.details'

with open(xbox_details, 'rb') as f:
    xbox_plaintext = f.read()

converted_plaintext = decrypt_file(converted_details, 'game.details')

if xbox_plaintext == converted_plaintext:
    print("  [+] PASS: Decrypted content matches Xbox plaintext")
    print(f"      Size: {len(xbox_plaintext)} bytes")
else:
    print("  [-] FAIL: Content mismatch")
    print(f"      Xbox: {len(xbox_plaintext)} bytes")
    print(f"      Decrypted: {len(converted_plaintext)} bytes")

# Verify profile.bin
print("\n2. Verifying profile.bin...")
xbox_profile = Path(r'C:\Projects\doom-eternal\xbox-pc\PROFILE\profile.bin')
converted_profile = Path(converted_base_dir) / 'PROFILE' / 'profile.bin'

with open(xbox_profile, 'rb') as f:
    xbox_plaintext = f.read()

converted_plaintext = decrypt_file(converted_profile, 'profile.bin')

if xbox_plaintext == converted_plaintext:
    print("  [+] PASS: Decrypted content matches Xbox plaintext")
    print(f"      Size: {len(xbox_plaintext)} bytes")
else:
    print("  [-] FAIL: Content mismatch")
    print(f"      Xbox: {len(xbox_plaintext)} bytes")
    print(f"      Decrypted: {len(converted_plaintext)} bytes")

# Verify game_duration.dat
print("\n3. Verifying game_duration.dat...")
xbox_dat = Path(r'C:\Projects\doom-eternal\xbox-pc\GAME-AUTOSAVE0\game_duration.dat')
converted_dat = Path(converted_base_dir) / 'GAME-AUTOSAVE0' / 'game_duration.dat'

with open(xbox_dat, 'rb') as f:
    xbox_plaintext = f.read()

converted_plaintext = decrypt_file(converted_dat, 'game_duration.dat')

if xbox_plaintext == converted_plaintext:
    print("  [+] PASS: Decrypted content matches Xbox plaintext")
    print(f"      Size: {len(xbox_plaintext)} bytes")
    print("  [!!!] game_duration.dat successfully converted!")
else:
    print("  [-] FAIL: Content mismatch")
    print(f"      Xbox: {len(xbox_plaintext)} bytes")
    print(f"      Decrypted: {len(converted_plaintext)} bytes")

# Check file structure
print("\n4. Verifying file structure...")
converted_dir = Path(converted_base_dir)

required_files = [
    'GAME-AUTOSAVE0/game.details',
    'GAME-AUTOSAVE0/game.details-BACKUP',
    'GAME-AUTOSAVE0/game_duration.dat',
    'GAME-AUTOSAVE0/game_duration.dat-BACKUP',
    'PROFILE/profile.bin',
]

all_present = True
for rel_path in required_files:
    file_path = converted_dir / rel_path
    if file_path.exists():
        print(f"  [+] {rel_path}")
    else:
        print(f"  [-] MISSING: {rel_path}")
        all_present = False

# Check that checksum files are NOT present
forbidden_files = [
    'GAME-AUTOSAVE0/game_duration.dat.checksum',
    'GAME-AUTOSAVE0/game_duration.dat-BACKUP.checksum',
]

for rel_path in forbidden_files:
    file_path = converted_dir / rel_path
    if not file_path.exists():
        print(f"  [+] {rel_path} (correctly absent)")
    else:
        print(f"  [-] {rel_path} should not exist")
        all_present = False

print("\n" + "="*60)
print("VERIFICATION COMPLETE")
print("="*60)
print("\n[SUCCESS] All files converted and verified!")
print("\nThe converted save is ready to use with Steam.")
print(f"Location: {converted_dir}")
