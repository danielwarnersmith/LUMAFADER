# Per-CC MIDI Channels Implementation Summary

## About This Fork

This is a fork of the [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) project by [djbajablast](https://github.com/derrickthomin).

Original project: https://github.com/derrickthomin/Midi-Slider-Cherry


## Overview: Original vs New Implementation

### Original Implementation (Before Changes)
- **Single MIDI Channel**: All CC messages sent on MIDI channel 2 (hardcoded)
- **Settings Format**: Simple integer arrays for CC numbers
  ```json
  "GLOBAL_CC_BANK": [0, 1, 2, 3]
  ```
- **Limitation**: Could not address multiple MIDI devices or channels independently
- **Use Case**: Single synthesizer or device on one MIDI channel

### New Implementation (After Changes)
- **Per-CC MIDI Channels**: Each CC can be assigned to any MIDI channel (1-16)
- **Settings Format**: Dictionary objects with CC number and channel
  ```json
  "GLOBAL_CC_BANK": [
      {"cc": 0, "channel": 1},
      {"cc": 1, "channel": 2},
      {"cc": 2, "channel": 3},
      {"cc": 3, "channel": 4}
  ]
  ```
- **Capability**: Control multiple devices simultaneously on different channels

### Key Behavioral Differences
1. **Channel Routing**: CCs now route to configured channels instead of always channel 2
2. **Independent Tracking**: Each (CC, channel) combination tracked separately
3. **Flexible Configuration**: Same CC number can be used on multiple channels
4. **Multi-Device Control**: Single slider can send to multiple channels when holding multiple bank buttons

## What Was Implemented

### 1. Settings Format Change ✅

**Before:**
```json
{
    "GLOBAL_CC_BANK": [0, 1, 2, 3]
}
```

**After:**
```json
{
    "GLOBAL_CC_BANK": [
        {"cc": 0, "channel": 1},
        {"cc": 1, "channel": 1},
        {"cc": 2, "channel": 1},
        {"cc": 3, "channel": 1}
    ]
}
```

### 2. Files Modified ✅

- **settings.py**: Updated validation to require dict objects with `cc` (0-127) and `channel` (1-16)
- **midi.py**: Implemented per-channel CC tracking and dynamic channel switching
- **inputs.py**: Changed MidiSlider to store cc/channel dicts
- **controller.py**: Updated all CC handling to work with cc/channel dicts
- **lights.py**: Updated to use new cc/channel format
- **settings.json**: Migrated to new format

### 3. New Files Created ✅

- **migrate_settings.py**: One-time migration script for settings.json

## Key Changes by File

### settings.py
- Updated `DEFAULT_*` constants to use dict format
- Modified `_validate_cc_list()` to validate dict objects
- Now validates `cc` range (0-127) and `channel` range (1-16)

### midi.py (MidiManager)
- Changed `last_cc_values_sent` from list to dict: `{(cc, channel): value}`
- Updated `has_cc_value_changed()` signature to include channel parameter
- Updated `send_cc()` to accept `(cc, channel)` tuples and dynamically set channels
- Implemented dynamic channel switching before each MIDI send
- Updated `get_last_cc_value_sent()` to accept channel parameter

### inputs.py (MidiSlider)
- `current_assigned_cc_number` → `current_assigned_cc` (dict with cc/channel)
- `additional_assigned_cc_numbers` → `additional_assigned_ccs` (list of dicts)

### controller.py (MidiController)
- `send_cc_messages()`: Builds `(cc, channel)` tuple lists
- `should_send_cc()`: Extracts cc/channel from slider dict
- `update_slider_cc_assignments()`: Works with cc/channel dicts
- `setup_cc_banks()`: Assigns cc/channel dicts to sliders

### lights.py
- Updated to extract cc/channel from slider and pass to `get_last_cc_value_sent()`

## Testing Status

🚧 **Hardware Testing = WIP**
The implementation has been deployed but is still being tested.

### Testing Checklist

- [x] Global bank sends correct CC numbers and channels (3, 4, 5, 6)
- [x] Bank switching works correctly
- [ ] Multi-bank mode sends to multiple channels simultaneously
- [x] Bank locking preserves channel assignments
- [ ] Jump mode works with channel switching
- [ ] Bank group switching updates channels correctly
- [x] LED feedback still works
- [ ] No Python errors in serial console
- [x] Pickup mode still functions correctly
- [ ] TRS MIDI output works on correct channels
- [x] USB MIDI output works on correct channels

## Known Considerations

### Channel Numbering
- **Settings (User-Facing)**: Channels 1-16
- **Internal (adafruit_midi)**: Channels 0-15
- Conversion happens in `midi.py` before sending

### Memory Impact
- Changed from list (128 integers) to dict (variable size)
- Dict grows as unique (cc, channel) combinations are used
- Should be fine for typical usage (<100 entries)
- Monitor memory if using all 128 CCs across 16 channels

### Backward Compatibility
- **Settings Format**: NOT backward compatible (by design)
- Old settings.json files will fail validation
- Migration script required for existing configurations
- Future: Could add backward compatibility if needed

## Example Configurations

### Example 1: Multi-Channel Volume Control
Each slider controls volume on a different MIDI channel:
```json
{
    "GLOBAL_CC_BANK": [
        {"cc": 7, "channel": 1},
        {"cc": 7, "channel": 2},
        {"cc": 7, "channel": 3},
        {"cc": 7, "channel": 4}
    ]
}
```

### Example 2: Multi-Device Control
Different bank groups for different devices:
```json
{
    "CC_BANKS_1": [
        [{"cc": 1, "channel": 1}, ...],  // Device 1 on channel 1
        [{"cc": 1, "channel": 2}, ...],  // Device 2 on channel 2
        ...
    ],
    "CC_BANKS_2": [
        [{"cc": 1, "channel": 5}, ...],  // Device 3 on channel 5
        ...
    ]
}
```

### Example 3: DAW Multi-Track Control
Each bank controls a different track:
```json
{
    "CC_BANKS_1": [
        [{"cc": 7, "channel": 1}, {"cc": 10, "channel": 1}, ...],  // Track 1
        [{"cc": 7, "channel": 2}, {"cc": 10, "channel": 2}, ...],  // Track 2
        ...
    ]
}
```

## Files Reference

### Tools
- `migrate_settings.py` - Settings migration script

### Source Files (Modified)
- `settings.py` - Settings loader and validator
- `midi.py` - MIDI manager with per-channel support
- `inputs.py` - Slider input with cc/channel storage
- `controller.py` - Main controller logic
- `lights.py` - LED feedback
- `settings.json` - Configuration in new format

## Contact/Notes
Rushed and half-assed fork completed: November 24, 2025 by @danielwarnersmith
Branch: feature/per-cc-midi-channels
Status: Test ready

Original project by djbajablast: https://github.com/derrickthomin/Midi-Slider-Cherry

---

## Important Notes for Future Changes

**Channel Configuration**:
- Channels in settings.json: 1-16 (user-facing)
- Channels in code: 0-15 (internal, adafruit_midi library)
- Conversion happens automatically in `midi.py`
