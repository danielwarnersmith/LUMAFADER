# LUMAFADER MIDI Controller - Project Context

## About This Fork

This is a fork of the [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) project by [djbajablast](https://github.com/derrickthomin).

Original project: https://github.com/derrickthomin/Midi-Slider-Cherry

## Project Overview

This is a CircuitPython-based MIDI controller with 4 sliders and 4 buttons, supporting multiple bank groups for extensive CC mapping. The controller sends MIDI messages over both USB and TRS MIDI connections.

## Architecture

### Core Components

- **code.py**: Main entry point
- **controller.py**: Main controller logic, manages banks and input processing
- **inputs.py**: Hardware input classes (MidiSlider, BankButton)
- **midi.py**: MIDI message sending and tracking (MidiManager)
- **lights.py**: LED/NeoPixel feedback
- **settings.py**: Settings loader and validator
- **constants.py**: Configuration constants
- **debug.py**: Debugging utilities

### Key Features

1. **Bank System**: 4 bank groups, each with 4 banks (16 banks total)
2. **Global Bank**: Always-accessible CC bank when no buttons are held
3. **Pickup Mode**: Prevents value jumps when switching banks
4. **Jump Mode**: Allows immediate value sending without pickup
5. **Bank Locking**: Double-press button to lock a bank
6. **Multi-Bank Assignment**: Hold multiple buttons to send to multiple CCs simultaneously

### Current MIDI Implementation

Currently, all MIDI messages are sent on **channel 2** (hardcoded as `out_channel=1` in midi.py, which is 0-indexed).

## Per-CC MIDI Channel Implementation

### Goal

Enable configuration of MIDI channels on a per-CC basis through settings.json, allowing different sliders/banks to send on different MIDI channels (1-16).

### Implementation Plan

#### 1. Settings Format Change

**Current format** (settings.json):
```json
{
    "GLOBAL_CC_BANK": [46, 46, 46, 46],
    "CC_BANKS_1": [
        [0, 5, 6, 7],
        [8, 9, 10, 11],
        ...
    ]
}
```

**New format**:
```json
{
    "GLOBAL_CC_BANK": [
        {"cc": 46, "channel": 1},
        {"cc": 46, "channel": 2},
        {"cc": 46, "channel": 3},
        {"cc": 46, "channel": 4}
    ],
    "CC_BANKS_1": [
        [
            {"cc": 0, "channel": 1},
            {"cc": 5, "channel": 1},
            {"cc": 6, "channel": 1},
            {"cc": 7, "channel": 1}
        ],
        ...
    ]
}
```

#### 2. Code Changes Required

**settings.py**:
- Update `_validate_cc_list()` to validate dict objects with `cc` (0-127) and `channel` (1-16)
- Update default constants to use new format

**midi.py (MidiManager)**:
- Change `last_cc_values_sent` from list to dict: `{(cc, channel): value}`
- Update `has_cc_value_changed(cc_number, channel, cc_value)` signature
- Update `send_cc(cc_channel_list, cc_value)` to accept list of `(cc, channel)` tuples
- Dynamically set `out_channel` before each send
- Update `get_last_cc_value_sent(cc_number, channel)` signature

**inputs.py (MidiSlider)**:
- Change `current_assigned_cc_number` to `current_assigned_cc` (dict with cc/channel)
- Change `additional_assigned_cc_numbers` to `additional_assigned_ccs` (list of dicts)

**controller.py (MidiController)**:
- Update `send_cc_messages()` to build `(cc, channel)` tuple lists
- Update `should_send_cc()` to extract cc/channel from slider dict
- Update `update_slider_cc_assignments()` to work with cc/channel dicts
- Update all CC number references to use dict access

#### 3. Migration Tool

The `migrate_settings.py` script will:
1. Read existing settings.json
2. Convert all integer CC values to `{"cc": value, "channel": 1}`
3. Write to settings.json.new for review
4. User manually applies after review

### Rollback Procedures

#### Git Rollback
```bash
cd ~/projects/LUMAFADER
git checkout main
git branch -D feature/per-cc-midi-channels
```

#### File Backup Rollback
```bash
cd ~/projects/LUMAFADER
cp settings.json.backup settings.json
cp settings.py.backup settings.py
cp midi.py.backup midi.py
cp inputs.py.backup inputs.py
cp controller.py.backup controller.py
```

#### Microcontroller Rollback
If deployed and issues occur:
```bash
# Copy backup files from local to microcontroller
cp ~/projects/LUMAFADER/*.backup /Volumes/LUMAFADER/
# Then rename on microcontroller to remove .backup extension
```

### Deployment to Microcontroller

After implementation and local validation:

1. **Connect microcontroller** (should mount at /Volumes/LUMAFADER)

2. **Copy modified files**:
```bash
cp ~/projects/LUMAFADER/settings.json /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/settings.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/midi.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/inputs.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/controller.py /Volumes/LUMAFADER/
```

3. **Eject and test**:
   - Safely eject microcontroller
   - Reconnect (it will auto-run code.py)
   - Use MIDI monitor to verify channels

4. **If issues occur**:
   - Copy backup files back
   - Or restore from git in local dir and re-deploy

### Testing Instructions

1. **MIDI Monitor Setup**:
   - Use a MIDI monitoring tool (e.g., MIDI Monitor on Mac, MIDI-OX on Windows)
   - Monitor both USB MIDI and TRS MIDI outputs

2. **Test Cases**:
   - Move each slider in global bank, verify channel assignment
   - Switch to each bank group, verify channels
   - Test multi-bank mode (hold 2+ buttons), verify multiple CC messages on correct channels
   - Test bank locking, verify channels persist
   - Test jump mode toggle, verify channels work correctly
   - Test edge cases: min/max CC values, all 16 channels

3. **Validation Criteria**:
   - All CC messages appear on configured channels
   - No regression in bank switching, pickup mode, or jump mode
   - Settings validation catches invalid configs
   - No errors in serial console output

## Important Notes

- **Channel Numbering**: MIDI channels are 1-16 in settings.json, but 0-15 in adafruit_midi library
- **Memory Constraints**: CircuitPython devices have limited RAM; keep code efficient
- **Pickup Mode**: Per-channel tracking means each (CC, channel) pair needs separate pickup state
- **Settings File**: Must be valid JSON; syntax errors will cause fallback to defaults

## Current State

- Project copied from microcontroller to ~/projects/LUMAFADER/
- Ready for implementation of per-CC MIDI channels feature
- Microcontroller can be safely ejected
- All work will be done in local directory

