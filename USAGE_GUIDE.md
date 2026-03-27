# DOOM Eternal Save Converter v2 - Quick Start Guide

## Prerequisites

1. **Python 3.7+** installed
2. **Cryptography library**: `pip install cryptography`
3. **Your Steam ID** (17-digit number)
4. **Xbox-PC save files**

## Step 1: Find Your Steam ID

Your Steam ID is a 17-digit number (Steam ID64 format).

### Method 1: Online Tool
1. Go to https://steamid.io/
2. Enter your Steam profile URL
3. Copy the **steamID64 (Dec)** value

Example: `76561198012345678`

### Method 2: Save Folder
Check your Steam save location:
```
C:\Users\<Username>\Saved Games\id Software\DOOMEternal\steam\<SteamID>\
```
The folder name is your Steam ID.

## Step 2: Locate Your Xbox-PC Save

Xbox-PC saves are typically at:
```
C:\Users\<Username>\Saved Games\id Software\DOOMEternal\base\savegame\<BethesdaID>\
```

This folder should contain:
- `GAME-AUTOSAVE0/` folder
- `PROFILE/` folder

## Step 3: Install Dependencies

Open Command Prompt or PowerShell and run:
```bash
pip install cryptography
```

## Step 4: Run the Converter

### Basic Usage

```bash
python doom_save_converter_v2.py <xbox_save_path> <steam_id> <output_path>
```

### Example

```bash
python doom_save_converter_v2.py "C:\Users\John\Saved Games\id Software\DOOMEternal\base\savegame\abc123" 76561198012345678 "C:\ConvertedSave"
```

### What Happens

The converter will:
1. Read your Xbox-PC save files
2. Derive encryption keys from your Steam ID
3. Encrypt all files with AES-GCM
4. Save to the output directory

You should see output like:
```
============================================================
DOOM Eternal Save Converter v2 - Xbox-PC to Steam
Using AES-GCM Encryption
============================================================

Converting game.details...
  [+] Converted: 246 bytes -> 274 bytes

Converting profile.bin...
  [+] Converted: 537053 bytes -> 537081 bytes

Converting game_duration.dat...
  [+] Converted: 422797 bytes -> 422825 bytes

Converting backup files...
  [+] Converted game.details-BACKUP: 244 -> 272 bytes
  [+] Converted game_duration.dat-BACKUP: 383796 -> 383824 bytes

============================================================
CONVERSION COMPLETE!
============================================================
```

## Step 5: Verify the Conversion (Optional)

Verify your converted save:

```bash
python src/verify_conversion.py <steam_id> <output_path>
```

Example:
```bash
python src/verify_conversion.py 76561198012345678 "C:\ConvertedSave"
```

You should see:
```
============================================================
VERIFYING AES-GCM CONVERTED SAVE
============================================================

1. Verifying game.details...
  [+] PASS: Decrypted content matches Xbox plaintext

2. Verifying profile.bin...
  [+] PASS: Decrypted content matches Xbox plaintext

3. Verifying game_duration.dat...
  [+] PASS: Decrypted content matches Xbox plaintext
  [!!!] game_duration.dat successfully converted!

============================================================
VERIFICATION COMPLETE
============================================================

[SUCCESS] All files converted and verified!
```

## Step 6: Backup Your Current Steam Save

**IMPORTANT**: Always backup before replacing saves!

1. Navigate to your Steam save location:
   ```
   C:\Users\<Username>\Saved Games\id Software\DOOMEternal\steam\<SteamID>\
   ```

2. Copy the entire folder to a safe location

3. Name it something like `DOOM_Steam_Backup_2025-01-15`

## Step 7: Copy Converted Files

1. Open the output directory (e.g., `C:\ConvertedSave`)
2. You should see:
   - `GAME-AUTOSAVE0/` folder
   - `PROFILE/` folder

3. Copy these folders to your Steam save location:
   ```
   C:\Users\<Username>\Saved Games\id Software\DOOMEternal\steam\<SteamID>\
   ```

4. Replace existing files when prompted

## Step 8: Launch DOOM Eternal

1. Open Steam
2. Launch DOOM Eternal
3. Your Xbox-PC progress should be fully restored!

## What Gets Transferred

✅ **Character Progress**
- All weapons and upgrades
- Runes and mods
- Sentinel Crystals and Praetor Suit upgrades

✅ **Collectibles**
- Codex entries
- Toys and skins
- Cheat codes

✅ **Game Progress**
- Mission completion
- Current checkpoint
- Difficulty settings

✅ **Settings**
- Game preferences
- Control settings

## Troubleshooting

### "Module 'cryptography' not found"

**Solution**: Install the cryptography library
```bash
pip install cryptography
```

### "Xbox save directory not found"

**Solution**: Check your path
- Ensure you're pointing to the folder containing `GAME-AUTOSAVE0` and `PROFILE`
- Use quotes around paths with spaces
- Check that the save files exist

### "Conversion complete but Steam doesn't recognize save"

**Solution**: Verify the following
1. You used the correct Steam ID
2. Files are in the correct Steam save location
3. You're logged into the same Bethesda account on both platforms
4. The folder structure is correct (GAME-AUTOSAVE0 and PROFILE folders)

### "Decryption failed during verification"

**Solution**: Check Steam ID
- Verify you're using the correct 17-digit Steam ID64
- Try finding it again using steamid.io
- Make sure there are no extra spaces or characters

### "Save loads but progress is wrong"

**Solution**: Check source save
- Ensure you converted the correct Xbox-PC save slot
- Verify the Xbox save isn't corrupted
- Try converting again from a fresh Xbox save

## Advanced Usage

### Convert Specific Save Slot

If you have multiple save slots, specify the exact one:
```bash
python src/doom_save_converter.py "C:\...\savegame\abc123\SLOT1" 76561198012345678 "C:\Output"
```

### Test Decryption Only

Test if a Steam save can be decrypted with your Steam ID:
```bash
python src/test_decrypt_with_steam_id.py 76561198012345678 game.details
```

## Important Notes

1. **Same Bethesda Account**: Both Xbox-PC and Steam must use the same Bethesda account
2. **Backup Everything**: Always keep backups of original saves
3. **Steam ID Required**: You must know your Steam ID for conversion
4. **One-Way**: This tool only converts Xbox-PC → Steam (not the reverse)
5. **Complete Transfer**: All data including mission checkpoint is preserved

## File Structure

After conversion, your output should look like:
```
Output/
├── GAME-AUTOSAVE0/
│   ├── game.details (274 bytes, encrypted)
│   ├── game.details-BACKUP (272 bytes, encrypted)
│   ├── game_duration.dat (~422,825 bytes, encrypted)
│   └── game_duration.dat-BACKUP (~383,824 bytes, encrypted)
└── PROFILE/
    └── profile.bin (537,081 bytes, encrypted)
```

## Quick Reference

### Convert Save
```bash
python src/doom_save_converter.py <xbox_dir> <steam_id> <output_dir>
```

### Verify Conversion
```bash
python src/verify_conversion.py <steam_id> <output_dir>
```

### Test Decryption
```bash
python src/test_decrypt_with_steam_id.py <steam_id> [filename]
```

### Find Steam ID
```bash
python src/extract_steam_id.py
```

## Getting Help

If you encounter issues:
1. Check this guide's troubleshooting section
2. Verify all prerequisites are met
3. Ensure file paths are correct
4. Check that you're using the correct Steam ID
5. Try the verification script to diagnose issues

## Success!

Once you see your Xbox-PC progress in DOOM Eternal on Steam, you're done! Enjoy your game with all your hard-earned progress intact.

Remember to keep your backups safe in case you need to revert or try again.
