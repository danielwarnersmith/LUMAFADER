# Deployment Instructions for Per-CC MIDI Channels Feature

## Overview

This document describes how to deploy the per-CC MIDI channels feature to your LUMAFADER microcontroller.

## Pre-Deployment Checklist

- [x] All code changes completed and committed
- [x] settings.json migrated to new format
- [x] Backup files created (*.backup)
- [ ] MIDI monitor software ready for testing
- [ ] Microcontroller connected and accessible

## Deployment Steps

### 1. Connect Microcontroller

Connect your LUMAFADER microcontroller via USB. It should mount at `/Volumes/LUMAFADER`.

Verify it's connected:
```bash
ls -la /Volumes/LUMAFADER
```

### 2. Create Safety Backup on Microcontroller

Before copying new files, create backups on the microcontroller itself:

```bash
cp /Volumes/LUMAFADER/settings.json /Volumes/LUMAFADER/settings.json.pre-channels
cp /Volumes/LUMAFADER/settings.py /Volumes/LUMAFADER/settings.py.pre-channels
cp /Volumes/LUMAFADER/midi.py /Volumes/LUMAFADER/midi.py.pre-channels
cp /Volumes/LUMAFADER/inputs.py /Volumes/LUMAFADER/inputs.py.pre-channels
cp /Volumes/LUMAFADER/controller.py /Volumes/LUMAFADER/controller.py.pre-channels
cp /Volumes/LUMAFADER/lights.py /Volumes/LUMAFADER/lights.py.pre-channels
```

### 3. Deploy Modified Files

Copy the updated files to the microcontroller:

```bash
cp ~/projects/LUMAFADER/settings.json /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/settings.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/midi.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/inputs.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/controller.py /Volumes/LUMAFADER/
cp ~/projects/LUMAFADER/lights.py /Volumes/LUMAFADER/
```

**Note:** You do NOT need to copy `migrate_settings.py` to the microcontroller - it's only used for the one-time migration.

### 4. Verify Files Were Copied

```bash
ls -lt /Volumes/LUMAFADER/*.py /Volumes/LUMAFADER/settings.json | head -10
```

You should see recent timestamps on all the copied files.

### 5. Safely Eject and Restart

```bash
diskutil eject /Volumes/LUMAFADER
```

The microcontroller will automatically restart and run the new code.

## Testing

### Required Tools

- MIDI monitor software:
  - **macOS**: MIDI Monitor (free from https://www.snoize.com/MIDIMonitor/)
  - **Windows**: MIDI-OX (free from http://www.midiox.com/)
  - **Linux**: KMidimon or `aseqdump`

### Test Procedure

1. **Open MIDI Monitor**
   - Configure it to monitor the LUMAFADER USB MIDI device
   - Also monitor TRS MIDI if you have it connected

2. **Test Global Bank (Default)**
   - With no buttons pressed, move each slider
   - Verify CC messages appear with correct CC numbers and channels
   - Default: All on channel 1 (unless you customized settings.json)

3. **Test Bank Switching**
   - Press and hold button 1 (bottom), move sliders
   - Verify different CC numbers and channels per your configuration
   - Release button, move sliders again - should return to global bank

4. **Test Multi-Bank Mode**
   - Hold multiple buttons simultaneously
   - Move sliders
   - Verify multiple CC messages sent (one per held button's bank)
   - Each should be on its configured channel

5. **Test Bank Locking**
   - Double-press a button to lock that bank
   - Release button - bank should stay active
   - Move sliders to verify it's still sending correct CCs/channels
   - Double-press again to unlock

6. **Test Jump Mode**
   - Hold middle two buttons + press top or bottom button to toggle
   - Verify pickup mode behavior changes appropriately
   - Channel assignments should remain correct

7. **Test Bank Group Switching**
   - Hold bottom button, tap top button = next bank group
   - Hold top button, tap bottom button = previous bank group
   - Verify CC/channel assignments change per your configuration

### Expected Results

- **Correct CC Numbers**: As defined in settings.json
- **Correct Channels**: As defined in settings.json (1-16)
- **No Errors**: Check serial console output (if connected) for error messages
- **LED Feedback**: Should still work correctly
- **Smooth Operation**: No crashes or hangs

### Common Issues

1. **No MIDI Output**
   - Check USB connection
   - Verify MIDI monitor is listening to correct device
   - Check serial console for Python errors

2. **Wrong Channels**
   - Verify settings.json has correct channel values (1-16)
   - Remember: MIDI channels 1-16 in settings, but 0-15 internally

3. **Python Errors**
   - Most likely: KeyError if any code still references old format
   - Check serial console for stack trace
   - Rollback if needed (see below)

4. **Validation Errors**
   - Settings validation failed - settings.json might have typos
   - Will fall back to default values
   - Check serial console output

## Rollback Procedures

### Quick Rollback from Microcontroller Backups

If something goes wrong, restore from the safety backups:

```bash
# Reconnect microcontroller
cp /Volumes/LUMAFADER/settings.json.pre-channels /Volumes/LUMAFADER/settings.json
cp /Volumes/LUMAFADER/settings.py.pre-channels /Volumes/LUMAFADER/settings.py
cp /Volumes/LUMAFADER/midi.py.pre-channels /Volumes/LUMAFADER/midi.py
cp /Volumes/LUMAFADER/inputs.py.pre-channels /Volumes/LUMAFADER/inputs.py
cp /Volumes/LUMAFADER/controller.py.pre-channels /Volumes/LUMAFADER/controller.py
cp /Volumes/LUMAFADER/lights.py.pre-channels /Volumes/LUMAFADER/lights.py
diskutil eject /Volumes/LUMAFADER
```

### Full Rollback from Local Backups

If microcontroller backups are lost, restore from local directory:

```bash
# Reconnect microcontroller
cp ~/projects/LUMAFADER/settings.json.backup /Volumes/LUMAFADER/settings.json
cp ~/projects/LUMAFADER/settings.py.backup /Volumes/LUMAFADER/settings.py
cp ~/projects/LUMAFADER/midi.py.backup /Volumes/LUMAFADER/midi.py
cp ~/projects/LUMAFADER/inputs.py.backup /Volumes/LUMAFADER/inputs.py
cp ~/projects/LUMAFADER/controller.py.backup /Volumes/LUMAFADER/controller.py
diskutil eject /Volumes/LUMAFADER
```

### Git Rollback (Local Development)

To rollback in local development directory:

```bash
cd ~/projects/LUMAFADER
git checkout main
git branch -D feature/per-cc-midi-channels
```

## Customizing MIDI Channels

After successful deployment, you can customize which CC messages go to which channels by editing `settings.json`:

### Example: Different Sliders on Different Channels

```json
{
    "GLOBAL_CC_BANK": [
        {"cc": 1, "channel": 1},
        {"cc": 2, "channel": 2},
        {"cc": 3, "channel": 3},
        {"cc": 4, "channel": 4}
    ],
    ...
}
```

This would send:
- Slider 1 → CC 1 on channel 1
- Slider 2 → CC 2 on channel 2
- Slider 3 → CC 3 on channel 3
- Slider 4 → CC 4 on channel 4

### Example: Same CC, Different Channels per Bank

```json
{
    "CC_BANKS_1": [
        [
            {"cc": 7, "channel": 1},
            {"cc": 7, "channel": 2},
            {"cc": 7, "channel": 3},
            {"cc": 7, "channel": 4}
        ],
        ...
    ]
}
```

All four sliders send CC 7, but each on a different MIDI channel.

### After Editing settings.json

1. Save the file
2. Copy to microcontroller: `cp ~/projects/LUMAFADER/settings.json /Volumes/LUMAFADER/`
3. Eject and restart: `diskutil eject /Volumes/LUMAFADER`
4. Test with MIDI monitor

## Success Criteria

✅ All sliders respond correctly
✅ CC numbers match settings.json
✅ MIDI channels match settings.json  
✅ Bank switching works correctly
✅ Multi-bank mode works correctly
✅ Bank locking works correctly
✅ Jump mode works correctly
✅ LED feedback works correctly
✅ No Python errors in serial console
✅ No crashes or hangs

## Support

If you encounter issues:

1. Check serial console output for error messages
2. Verify settings.json is valid JSON (use a JSON validator)
3. Try the default settings by temporarily renaming settings.json
4. Check PROJECT_CONTEXT.md for implementation details
5. Restore from backups if needed

## Next Steps

After successful deployment and testing:

1. Document your custom channel mappings
2. Consider merging feature branch to main: `git checkout main && git merge feature/per-cc-midi-channels`
3. Keep backups of your custom settings.json
4. Share your configuration with others if helpful!

