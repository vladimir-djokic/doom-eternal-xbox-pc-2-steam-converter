# DOOM Eternal Save Converter v2 - Xbox-PC to Steam

A Python tool to convert DOOM Eternal save files from Xbox-PC format to Steam format, enabling you to transfer your progress between platforms.

## Overview

The converter analyzes the differences between Xbox-PC and Steam save formats:

1. **Encryption**: Steam saves use AES-GCM encryption with account-specific keys
2. **File Structure**: Different file sizes and formats between platforms
3. **Key Derivation**: Keys derived from Steam ID and filename using SHA-256

The converter uses your Steam ID to properly encrypt Xbox-PC save files into Steam format.

## Requirements

- Python 3.7 or higher
- `cryptography` library: `pip install cryptography`
- Your Xbox-PC save files
- Your Steam ID (17-digit Steam ID64)

## Installation

1. Install Python 3.7+ from [python.org](https://www.python.org/)
2. Install the cryptography library:
   ```bash
   pip install cryptography
   ```
3. Download `doom_save_converter_v2.py`

## Finding Your Steam ID

You need your 17-digit Steam ID64. Find it at:
- https://steamid.io/ (enter your Steam profile URL)
- Or check your Steam save folder: `C:\Users\<Username>\Saved Games\id Software\DOOMEternal\steam\<SteamID>\`

Example Steam ID: `76561198012345678`

## Usage

### Basic Conversion

```bash
python doom_save_converter_v2.py <xbox_save_dir> <steam_id> [output_dir]
```

**Example:**
```bash
python doom_save_converter_v2.py "C:\Xbox-Save" 76561198012345678 "C:\Converted-Steam"
```

### Parameters

- `xbox_save_dir`: Path to your Xbox-PC save directory
- `steam_id`: Your 17-digit Steam ID64
- `output_dir`: (Optional) Where to save converted files (default: `converted-steam-v2`)

### Finding Your Xbox-PC Save

Xbox-PC saves are typically at:
```
C:\Users\<Username>\Saved Games\id Software\DOOMEternal\base\savegame\<BethesdaID>\
```

## What Gets Converted

### ✅ Fully Converted Files

All files are now fully converted with proper AES-GCM encryption:

1. **game.details** - Game metadata and settings
   - Xbox: 246 bytes (plaintext)
   - Steam: 274 bytes (encrypted: 12-byte nonce + ciphertext + 16-byte tag)

2. **profile.bin** - Character progress, unlocks, upgrades
   - Xbox: 537,053 bytes (plaintext)
   - Steam: 537,081 bytes (encrypted)

3. **game_duration.dat** - Mission checkpoint and progress
   - Xbox: ~422,797 bytes (plaintext)
   - Steam: ~422,825 bytes (encrypted)
   - **Now fully converted!** (v1 couldn't convert this)

4. **Backup files** - All `-BACKUP` files are also converted

### What Transfers

✅ **Character progress** (weapons, upgrades, runes)
✅ **Collectibles and unlocks**
✅ **Game settings and preferences**
✅ **Mission checkpoint** (from game_duration.dat)
✅ **Save slot metadata**
✅ **Complete game state**

### Encryption Details

Steam saves use **AES-GCM encryption**:
- **Algorithm**: AES-128-GCM (authenticated encryption)
- **Key Derivation**: SHA-256 hash of AAD (Additional Authenticated Data)
- **AAD Format**: `{SteamID}MANCUBUS{filename}`
- **Structure**: 12-byte nonce + ciphertext + 16-byte authentication tag

Example for `game.details`:
```
AAD = "76561198012345678MANCUBUSgame.details"
Key = SHA256(AAD)[:16]  # First 16 bytes
Encrypted = Nonce(12) + AES-GCM-Encrypt(plaintext, key, AAD) + Tag(16)
```

## Conversion Process

1. **Derive Keys**: Generate AES keys from your Steam ID and filenames
2. **Encrypt game.details**: Apply AES-GCM encryption
3. **Encrypt profile.bin**: Apply AES-GCM encryption
4. **Encrypt game_duration.dat**: Apply AES-GCM encryption (fully converted!)
5. **Process Backups**: Convert backup files using the same method

## Verification

Verify your converted save:

```bash
python src/verify_conversion.py <steam_id> [converted_dir]
```

This will:
- Decrypt converted files and compare with Xbox originals
- Verify encryption was applied correctly
- Check file structure matches Steam format

## Using the Converted Save

1. **Backup your current Steam save** (important!)
   ```
   C:\Users\<Username>\Saved Games\id Software\DOOMEternal\steam\<SteamID>\
   ```

2. **Copy converted files** to the Steam save location

3. **Launch DOOM Eternal** through Steam

4. Your Xbox-PC progress should be fully restored!

## Troubleshooting

### "Module 'cryptography' not found"
Install the cryptography library:
```bash
pip install cryptography
```

### "Xbox save directory not found"
- Check the path to your Xbox-PC save
- Ensure you're pointing to the directory containing `GAME-AUTOSAVE0` and `PROFILE` folders

### Converted save not recognized by Steam
- Verify you used the correct Steam ID
- Ensure the save is copied to the correct Steam save location
- Check that you're logged into the same Bethesda account

## Technical Details

### Encryption Method
- **Algorithm**: AES-128-GCM (Galois/Counter Mode)
- **Key Size**: 128 bits (16 bytes)
- **Nonce Size**: 96 bits (12 bytes)
- **Tag Size**: 128 bits (16 bytes)
- **Key Derivation**: SHA-256(AAD)[:16]

### File Structure
```
Steam Save/
├── GAME-AUTOSAVE0/
│   ├── game.details (encrypted)
│   ├── game.details-BACKUP (encrypted)
│   ├── game_duration.dat (encrypted)
│   └── game_duration.dat-BACKUP (encrypted)
└── PROFILE/
    └── profile.bin (encrypted)
```

### Platform Differences

| Feature | Xbox-PC | Steam |
|---------|---------|-------|
| game.details | Plaintext (246 bytes) | AES-GCM encrypted (274 bytes) |
| profile.bin | Plaintext (537,053 bytes) | AES-GCM encrypted (537,081 bytes) |
| game_duration.dat | Plaintext (~422,797 bytes) | AES-GCM encrypted (~422,825 bytes) |
| Checksum files | Yes (.checksum) | No |
| Encryption | None | AES-GCM per file |

## Additional Tools

### Test Decryption
```bash
python src/test_decrypt_with_steam_id.py <steam_id> [filename]
```

### Extract Steam ID
```bash
python src/extract_steam_id.py
```

## Credits

Based on analysis of [DOOMSaveManager](https://github.com/GoobyCorp/DOOMSaveManager) by GoobyCorp, which revealed the AES-GCM encryption method used by DOOM Eternal.

## License

This tool is provided as-is for personal use. Always backup your saves before conversion.

## Version History

### v2.0 (Current)
- ✅ Proper AES-GCM encryption implementation
- ✅ Full game_duration.dat conversion
- ✅ No data loss - complete save transfer
- ✅ Based on DOOMSaveManager analysis

### v1.0 (Deprecated)
- ❌ Incorrect XOR encryption assumption
- ❌ Could not convert game_duration.dat
- ❌ Required Steam reference save for key extraction
