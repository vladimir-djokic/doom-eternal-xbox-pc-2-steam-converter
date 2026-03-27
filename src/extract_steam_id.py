#!/usr/bin/env python3
"""
Extract Steam ID from existing Steam save directory structure.
"""

import os
from pathlib import Path

def steam_id3_to_id64(id3):
    """Convert Steam ID3 to Steam ID64."""
    # Steam ID64 = 76561197960265728 + ID3
    return 76561197960265728 + int(id3)

def find_steam_id_from_saves():
    """Try to find Steam ID from save game locations."""
    
    print("Searching for Steam ID...")
    print("="*60)
    
    # Check Saved Games location
    saved_games = Path(os.path.expanduser("~")) / r"Saved Games" / "id Software" / "DOOMEternal" / "steam"
    
    if saved_games.exists():
        print(f"\nFound Steam saves at: {saved_games}")
        steam_dirs = [d for d in saved_games.iterdir() if d.is_dir()]
        
        if steam_dirs:
            for steam_dir in steam_dirs:
                steam_id = steam_dir.name
                print(f"\n  Steam ID (64-bit): {steam_id}")
                
                # Check if it's a valid Steam ID64
                try:
                    id_int = int(steam_id)
                    if id_int > 76561197960265728:  # Valid Steam ID64 range
                        print(f"  [+] Valid Steam ID64 found!")
                        return steam_id
                except:
                    pass
    
    # Check our test directory
    test_steam = Path(r"C:\Projects\doom-eternal\steam")
    if test_steam.exists():
        print(f"\nChecking test directory: {test_steam}")
        # For our test, we can infer from the reference save
        print("  Note: Using reference Steam save in project directory")
        print("  You'll need to provide your actual Steam ID for conversion")
    
    print("\nCouldn't automatically detect Steam ID.")
    print("\nTo find your Steam ID:")
    print("1. Go to https://steamid.io/")
    print("2. Enter your Steam profile URL")
    print("3. Use the steamID64 (Dec) value")
    print("\nOr check your save location:")
    print(f"   {saved_games}")
    
    return None

if __name__ == "__main__":
    steam_id = find_steam_id_from_saves()
    
    if steam_id:
        print("\n" + "="*60)
        print(f"Use this Steam ID for conversion: {steam_id}")
        print("="*60)
