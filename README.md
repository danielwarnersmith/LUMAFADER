# LUMAFADER

A CircuitPython-based MIDI controller with 4 sliders and 4 buttons, featuring extensive bank management and per-CC MIDI channel configuration.

## About This Fork

This is a fork of the [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) project by [djbajablast](https://github.com/derrickthomin).

**Original project**: https://github.com/derrickthomin/Midi-Slider-Cherry

## Features

### Hardware
- 4 long-throw faders (sliders)
- 4 bank selection buttons
- NeoPixel LED feedback
- USB MIDI output
- TRS MIDI output (3.5mm jack)
- Raspberry Pi Pico-based (RP2040)

### Software Features
- **Per-CC MIDI Channels**: Each CC can be assigned to any MIDI channel (1-16)
- **Bank System**: 4 bank groups × 4 banks = 16 total banks (68 parameters)
- **Global Bank**: Always-accessible bank when no buttons are held
- **Pickup Mode**: Prevents value jumps when switching banks
- **Jump Mode**: Allows immediate value sending without pickup
- **Bank Locking**: Double-press button to lock a bank
- **Multi-Bank Mode**: Hold multiple buttons to send to multiple CCs simultaneously
- **LED Feedback**: Visual indication of active banks and modes

## Version 2.0 - Per-CC MIDI Channels

This fork adds support for per-CC MIDI channel configuration, enabling:
- Control multiple devices on different MIDI channels simultaneously
- Multi-timbral synthesizer control (different channels = different sounds)
- DAW multi-track control (each track on a different channel)
- Elektron Octatrack track control (channels 1-8 = tracks 1-8)
- Multiple hardware devices through one MIDI connection

### Settings Format

Each CC assignment now includes a channel:

```json
{
    "GLOBAL_CC_BANK": [
        {"cc": 46, "channel": 3},
        {"cc": 46, "channel": 4},
        {"cc": 46, "channel": 5},
        {"cc": 46, "channel": 6}
    ],
    "CC_BANKS_1": [
        [
            {"cc": 1, "channel": 1},
            {"cc": 2, "channel": 1},
            {"cc": 3, "channel": 1},
            {"cc": 4, "channel": 1}
        ],
        ...
    ]
}
```

## Documentation

- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Detailed implementation notes
- **[DEPLOYMENT_INSTRUCTIONS.md](DEPLOYMENT_INSTRUCTIONS.md)** - Deployment guide
- **[PROJECT_CONTEXT.md](PROJECT_CONTEXT.md)** - Architecture documentation

## Quick Start

1. **Hardware Setup**: Connect your LUMAFADER via USB
2. **Configuration**: Edit `settings.json` to configure CC numbers and channels
3. **Deploy**: Copy files to the mounted CircuitPython device
4. **Test**: Use a MIDI monitor to verify CC messages and channels

## Use Cases

### Multi-Device Control
Control multiple synthesizers or drum machines on different MIDI channels:
```json
"GLOBAL_CC_BANK": [
    {"cc": 7, "channel": 1},  // Device 1 volume
    {"cc": 7, "channel": 2},  // Device 2 volume
    {"cc": 7, "channel": 3},  // Device 3 volume
    {"cc": 7, "channel": 4}   // Device 4 volume
]
```

### DAW Multi-Track
Each bank controls a different track in your DAW:
```json
"CC_BANKS_1": [
    [{"cc": 7, "channel": 1}, ...],  // Track 1
    [{"cc": 7, "channel": 2}, ...],  // Track 2
    [{"cc": 7, "channel": 3}, ...],  // Track 3
    [{"cc": 7, "channel": 4}, ...]   // Track 4
]
```

### Elektron Octatrack
Direct track volume control:
```json
"GLOBAL_CC_BANK": [
    {"cc": 46, "channel": 3},  // OT Track 4
    {"cc": 46, "channel": 4},  // OT Track 5
    {"cc": 46, "channel": 5},  // OT Track 6
    {"cc": 46, "channel": 6}   // OT Track 7
]
```

## Technical Details

- **Platform**: CircuitPython 8.2.6
- **Microcontroller**: Raspberry Pi Pico (RP2040)
- **MIDI Library**: Adafruit MIDI
- **Language**: Python
- **Memory**: Optimized for CircuitPython memory constraints

## Credits

- **Original Project**: [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) by [djbajablast](https://github.com/derrickthomin)
- **Per-CC MIDI Channels**: This fork (November 2025)

## License

See original project for license information.

## Links

- **Original Project**: https://github.com/derrickthomin/Midi-Slider-Cherry
- **Original Author**: https://github.com/derrickthomin
- **Project Writeup**: www.djbajablast.com/post/lumafader68

