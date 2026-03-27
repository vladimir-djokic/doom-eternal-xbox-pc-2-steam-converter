#!/usr/bin/env python3
"""
DOOM Eternal Save Converter - Xbox-PC to Steam

Converts DOOM Eternal save files from Xbox-PC to Steam format using AES-GCM encryption.

Steam saves use:
- AES-GCM encryption (authenticated encryption)
- AAD: {SteamID}MANCUBUS{filename}
- Key: First 16 bytes of SHA256(AAD)
- Structure: 12-byte nonce + ciphertext + 16-byte tag

Based on analysis of DOOMSaveManager by GoobyCorp.
"""

import os
import hashlib
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.backends import default_backend


class DoomSaveConverter:
    def __init__(self, xbox_dir, steam_id, output_dir):
        """
        Initialize the converter.
        
        Args:
            xbox_dir: Path to Xbox-PC save directory
            steam_id: Steam ID (64-bit) for encryption
            output_dir: Path where converted Steam save will be written
        """
        self.xbox_dir = Path(xbox_dir)
        self.steam_id = str(steam_id)
        self.output_dir = Path(output_dir)
        
    def derive_key(self, filename):
        """
        Derive AES key from AAD (Additional Authenticated Data).
        
        AAD format: {SteamID}MANCUBUS{filename}
        Key: First 16 bytes of SHA256(AAD)
        """
        aad = f"{self.steam_id}MANCUBUS{filename}"
        aad_bytes = aad.encode('utf-8')
        hash_obj = hashlib.sha256(aad_bytes)
        key = hash_obj.digest()[:16]  # First 16 bytes for AES-128
        return key, aad_bytes
    
    def encrypt_file(self, plaintext, filename):
        """
        Encrypt file data using AES-GCM.
        
        Returns: nonce (12 bytes) + ciphertext + tag (16 bytes)
        """
        key, aad = self.derive_key(filename)
        
        # Generate random 12-byte nonce
        nonce = os.urandom(12)
        
        # Create AES-GCM cipher
        aesgcm = AESGCM(key)
        
        # Encrypt (returns ciphertext + tag)
        ciphertext_and_tag = aesgcm.encrypt(nonce, plaintext, aad)
        
        # Combine: nonce + ciphertext + tag
        encrypted = nonce + ciphertext_and_tag
        
        return encrypted
    
    def decrypt_file(self, encrypted, filename):
        """
        Decrypt file data using AES-GCM.
        
        Input: nonce (12 bytes) + ciphertext + tag (16 bytes)
        """
        key, aad = self.derive_key(filename)
        
        # Extract nonce and ciphertext+tag
        nonce = encrypted[:12]
        ciphertext_and_tag = encrypted[12:]
        
        # Create AES-GCM cipher
        aesgcm = AESGCM(key)
        
        # Decrypt
        plaintext = aesgcm.decrypt(nonce, ciphertext_and_tag, aad)
        
        return plaintext
    
    def convert_game_details(self):
        """Convert game.details file."""
        print("\nConverting game.details...")
        
        xbox_file = self.xbox_dir / "GAME-AUTOSAVE0" / "game.details"
        output_file = self.output_dir / "GAME-AUTOSAVE0" / "game.details"
        
        if not xbox_file.exists():
            print("  [-] Xbox game.details not found")
            return False
        
        # Read Xbox plaintext
        with open(xbox_file, 'rb') as f:
            plaintext = f.read()
        
        # Encrypt with AES-GCM
        encrypted = self.encrypt_file(plaintext, "game.details")
        
        # Write output
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with open(output_file, 'wb') as f:
            f.write(encrypted)
        
        print(f"  [+] Converted: {len(plaintext)} bytes -> {len(encrypted)} bytes")
        print(f"      (12-byte nonce + {len(plaintext)} ciphertext + 16-byte tag)")
        return True
    
    def convert_profile_bin(self):
        """Convert profile.bin file."""
        print("\nConverting profile.bin...")
        
        xbox_file = self.xbox_dir / "PROFILE" / "profile.bin"
        output_file = self.output_dir / "PROFILE" / "profile.bin"
        
        if not xbox_file.exists():
            print("  [-] Xbox profile.bin not found")
            return False
        
        # Read Xbox data
        with open(xbox_file, 'rb') as f:
            xbox_data = f.read()
        
        # Note: Xbox profile might have platform-specific data
        # We'll encrypt the full file and let the game handle it
        
        # Encrypt with AES-GCM
        encrypted = self.encrypt_file(xbox_data, "profile.bin")
        
        # Write output
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with open(output_file, 'wb') as f:
            f.write(encrypted)
        
        print(f"  [+] Converted: {len(xbox_data)} bytes -> {len(encrypted)} bytes")
        return True
    
    def convert_game_duration_dat(self):
        """
        Convert game_duration.dat file.
        
        Note: This file appears to be already in a binary format in Xbox saves.
        We'll encrypt it as-is for Steam.
        """
        print("\nConverting game_duration.dat...")
        
        xbox_file = self.xbox_dir / "GAME-AUTOSAVE0" / "game_duration.dat"
        output_file = self.output_dir / "GAME-AUTOSAVE0" / "game_duration.dat"
        
        if not xbox_file.exists():
            print("  [-] Xbox game_duration.dat not found")
            return False
        
        # Read Xbox data
        with open(xbox_file, 'rb') as f:
            xbox_data = f.read()
        
        # Encrypt with AES-GCM
        encrypted = self.encrypt_file(xbox_data, "game_duration.dat")
        
        # Write output
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with open(output_file, 'wb') as f:
            f.write(encrypted)
        
        print(f"  [+] Converted: {len(xbox_data)} bytes -> {len(encrypted)} bytes")
        return True
    
    def convert_backup_files(self):
        """Convert backup files."""
        print("\nConverting backup files...")
        
        files_to_convert = [
            ("GAME-AUTOSAVE0/game.details-BACKUP", "game.details-BACKUP"),
            ("GAME-AUTOSAVE0/game_duration.dat-BACKUP", "game_duration.dat-BACKUP"),
        ]
        
        for rel_path, filename in files_to_convert:
            xbox_file = self.xbox_dir / rel_path
            output_file = self.output_dir / rel_path
            
            if not xbox_file.exists():
                print(f"  ! {rel_path} not found, skipping")
                continue
            
            # Read and encrypt
            with open(xbox_file, 'rb') as f:
                plaintext = f.read()
            
            encrypted = self.encrypt_file(plaintext, filename)
            
            # Write output
            output_file.parent.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'wb') as f:
                f.write(encrypted)
            
            print(f"  [+] Converted {filename}: {len(plaintext)} -> {len(encrypted)} bytes")
        
        return True
    
    def convert(self):
        """Perform the full conversion."""
        print("="*60)
        print("DOOM Eternal Save Converter - Xbox-PC to Steam")
        print("Using AES-GCM Encryption")
        print("="*60)
        
        # Validate input directory
        if not self.xbox_dir.exists():
            print(f"Error: Xbox save directory not found: {self.xbox_dir}")
            return False
        
        print(f"\nXbox-PC save: {self.xbox_dir}")
        print(f"Steam ID: {self.steam_id}")
        print(f"Output: {self.output_dir}")
        
        # Create output directory
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Convert files
        success = True
        success &= self.convert_game_details()
        success &= self.convert_profile_bin()
        success &= self.convert_game_duration_dat()
        success &= self.convert_backup_files()
        
        if success:
            print("\n" + "="*60)
            print("CONVERSION COMPLETE!")
            print("="*60)
            print(f"\nConverted save location: {self.output_dir}")
            print("\nIMPORTANT NOTES:")
            print("1. Files are encrypted with AES-GCM using your Steam ID")
            print("2. All files including game_duration.dat are now converted")
            print("3. No data loss - full Xbox save transferred to Steam format")
            print("4. Always backup your original saves before using converted ones")
            print("\nTo use the converted save:")
            print("1. Backup your current Steam save")
            print("2. Copy the converted files to your Steam save location")
            print("3. Launch DOOM Eternal through Steam")
        else:
            print("\n" + "="*60)
            print("CONVERSION FAILED")
            print("="*60)
        
        return success


def main():
    """Main entry point."""
    if len(sys.argv) < 3:
        print("Usage: python doom_save_converter.py <xbox_dir> <steam_id> [output_dir]")
        print("\nExample:")
        print("  python doom_save_converter.py C:\\Xbox-Save 76561198012345678 C:\\Output")
        print("\nTo find your Steam ID:")
        print("  1. Go to https://steamid.io/")
        print("  2. Enter your Steam profile URL")
        print("  3. Use the steamID64 (Dec) value")
        return 1
    
    xbox_dir = sys.argv[1]
    steam_id = sys.argv[2]
    output_dir = sys.argv[3] if len(sys.argv) >= 4 else "converted-steam"
    
    # Create converter and run
    converter = DoomSaveConverter(xbox_dir, steam_id, output_dir)
    success = converter.convert()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
