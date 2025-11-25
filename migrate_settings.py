#!/usr/bin/env python3
"""
Migration script to convert settings.json from old format (plain integers) 
to new format (objects with cc and channel).

Usage:
    python migrate_settings.py

This will create settings.json.new for review. After reviewing:
    cp settings.json settings.json.original
    mv settings.json.new settings.json
"""

import json
import sys

def migrate_cc_value(value, default_channel=1):
    """
    Convert a CC value to the new format.
    
    Args:
        value: Either an int (old format) or dict (already new format)
        default_channel: Default MIDI channel to use (1-16)
    
    Returns:
        Dict with 'cc' and 'channel' keys
    """
    if isinstance(value, int):
        return {"cc": value, "channel": default_channel}
    elif isinstance(value, dict):
        # Already in new format, validate it has required keys
        if 'cc' in value and 'channel' in value:
            return value
        else:
            raise ValueError(f"Invalid CC dict format: {value}")
    else:
        raise ValueError(f"Unexpected CC value type: {type(value)}")

def migrate_cc_list(cc_list, default_channel=1):
    """
    Convert a list of CC values to the new format.
    
    Args:
        cc_list: List of CC values (ints or dicts)
        default_channel: Default MIDI channel to use
    
    Returns:
        List of dicts with 'cc' and 'channel' keys
    """
    return [migrate_cc_value(value, default_channel) for value in cc_list]

def migrate_cc_banks(banks, default_channel=1):
    """
    Convert a 4x4 array of CC banks to the new format.
    
    Args:
        banks: List of 4 lists, each containing 4 CC values
        default_channel: Default MIDI channel to use
    
    Returns:
        List of 4 lists of dicts with 'cc' and 'channel' keys
    """
    return [migrate_cc_list(bank, default_channel) for bank in banks]

def migrate_settings(input_file="settings.json", output_file="settings.json.new"):
    """
    Migrate settings.json to new format.
    
    Args:
        input_file: Path to input settings file
        output_file: Path to output settings file
    """
    print(f"Reading settings from {input_file}...")
    
    try:
        with open(input_file, 'r') as f:
            settings = json.load(f)
    except FileNotFoundError:
        print(f"Error: {input_file} not found!")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {input_file}: {e}")
        sys.exit(1)
    
    print("Migrating settings to new format...")
    
    # Migrate GLOBAL_CC_BANK
    if "GLOBAL_CC_BANK" in settings:
        settings["GLOBAL_CC_BANK"] = migrate_cc_list(settings["GLOBAL_CC_BANK"])
        print("  ✓ Migrated GLOBAL_CC_BANK")
    
    # Migrate CC_BANKS_1 through CC_BANKS_4
    for i in range(1, 5):
        bank_key = f"CC_BANKS_{i}"
        if bank_key in settings:
            settings[bank_key] = migrate_cc_banks(settings[bank_key])
            print(f"  ✓ Migrated {bank_key}")
    
    print(f"\nWriting migrated settings to {output_file}...")
    
    try:
        with open(output_file, 'w') as f:
            json.dump(settings, f, indent=4)
        print(f"✓ Migration complete! Settings written to {output_file}")
        print(f"\nNext steps:")
        print(f"  1. Review {output_file}")
        print(f"  2. If it looks good:")
        print(f"     cp {input_file} {input_file}.original")
        print(f"     mv {output_file} {input_file}")
    except Exception as e:
        print(f"Error writing to {output_file}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    migrate_settings()

