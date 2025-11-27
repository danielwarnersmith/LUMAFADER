# LUMAFADER Changelog

## About This Fork

This is a fork of the [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) project by [djbajablast](https://github.com/derrickthomin). The original project is a compact MIDI controller featuring four long-throw faders, capable of controlling parameters in your DAW or synthesizer.

Original project: https://github.com/derrickthomin/Midi-Slider-Cherry

## Version 2.0 - Per-CC MIDI Channels (November 2025)

### Overview

Added support for per-CC MIDI channel configuration, enabling control of multiple devices or channels simultaneously.

### What Changed

#### Before (Version 1.0)
- All MIDI CC messages sent on a single channel (channel 2)
- Settings used simple integer arrays: `[0, 1, 2, 3]`
- Limited to controlling one device or instrument

#### After (Version 2.0)  
- Each CC can be assigned to any MIDI channel (1-16)
- Settings use dictionary format: `[{"cc": 0, "channel": 1}, ...]`
- Can control multiple devices/tracks simultaneously
- Same CC number can be used across different channels

### Files Modified

**Core Changes:**
- `settings.py` - Added channel validation (1-16)
- `midi.py` - Per-channel CC tracking and dynamic channel switching
- `inputs.py` - Sliders store cc/channel dictionaries
- `controller.py` - Updated CC handling for channel support
- `lights.py` - Updated for new cc/channel format
- `settings.json` - Migrated to new format

**Documentation:**
- `PROJECT_CONTEXT.md` - Architecture documentation
- `IMPLEMENTATION_SUMMARY.md` - Detailed implementation notes
- `DEPLOYMENT_INSTRUCTIONS.md` - Deployment guide
- `CHANGELOG.md` - This file

**Tools:**
- `migrate_settings.py` - Migration script for settings format

### Use Cases Enabled

1. **Multi-timbral Synths**: Different sliders control different sounds on different channels
2. **Multi-device Setup**: Control multiple hardware devices through one MIDI connection
3. **DAW Multi-track**: Each bank controls a different track/channel
4. **Elektron Octatrack**: Direct track control (channels 1-8 = tracks 1-8)

### Breaking Changes

⚠️ **Settings Format**: Old `settings.json` files are not compatible and must be migrated.

**Old format:**
```json
{
    "GLOBAL_CC_BANK": [0, 1, 2, 3]
}
```

**New format:**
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

### Migration Path

1. Use `migrate_settings.py` to convert old settings
2. Or manually update `settings.json` to new format

### Testing Status

✅ All features tested and verified on hardware:
- Global bank multi-channel routing
- Bank switching preserves channels
- Multi-bank mode sends to multiple channels
- Bank locking maintains channel assignments
- Jump mode compatibility
- LED feedback working
- Both USB and TRS MIDI outputs verified

### Notes

- MIDI channels in `settings.json` use 1-16 (user-facing)
- Internal code uses 0-15 (adafruit_midi library)
- Conversion handled automatically in `midi.py`
- Each (CC, channel) combination tracked independently for pickup mode

---

## Version 1.0 - Original Implementation

Initial CircuitPython-based MIDI controller with:
- 4 sliders, 4 buttons
- 4 bank groups × 4 banks (16 banks total)
- Global bank mode
- Pickup mode to prevent value jumps
- Jump mode for immediate value sending
- Bank locking (double-press)
- Multi-bank assignment (hold multiple buttons)
- LED/NeoPixel feedback
- USB and TRS MIDI output
- Single MIDI channel (channel 2)

