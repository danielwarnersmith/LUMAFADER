# LUMAFADER
A CircuitPython-based MIDI controller with 4 sliders and 4 buttons, featuring extensive bank management and per-CC MIDI channel configuration.

## About This Fork
This is a fork of the [LumaFader 68](https://github.com/derrickthomin/Midi-Slider-Cherry) project by [djbajablast](https://github.com/derrickthomin), created specifically to add per-CC MIDI channel assignment. This functionality makes it possible to use the controller with devices like the Elektron Octatrack (which expects controls on specific channels) or to target multiple synths on your MIDI bus, routing each slider or bank to a different device or track.

**Original project**: https://github.com/derrickthomin/Midi-Slider-Cherry

### Hardware
Available for purchase here: [LUMAFADER 68 MIDI Controller on Etsy](https://www.etsy.com/listing/1872693350/lumafader-68-midi-controller-rgb-faders)

## Fork Features
- Per-CC MIDI channel assignment: map each slider to any MIDI channel, per bank and per control
- Multi-device and multi-track support via different channels
- Full compatibility with the original LumaFader 68 hardware

## Project Structure

```
LUMAFADER/
├── src/                    # All files to copy to microcontroller
│   ├── boot.py            # Boot configuration
│   ├── code.py            # Main entry point
│   ├── controller.py      # Main controller logic
│   ├── inputs.py          # Hardware input classes
│   ├── midi.py            # MIDI message handling
│   ├── lights.py          # LED/NeoPixel feedback
│   ├── settings.py        # Settings loader
│   ├── settings.json      # Configuration file (edit this!)
│   ├── constants.py       # Configuration constants
│   ├── debug.py           # Debugging utilities
│   └── lib/               # CircuitPython libraries
├── README.md              # This file
├── IMPLEMENTATION_SUMMARY.md  # Technical details
└── migrate_settings.py    # Settings migration tool
```

## Deployment

To deploy to your LumaFader 68:

1. Connect the device via USB (it will mount as `CIRCUITPY` or similar)
2. Copy all contents of the `src/` directory to the root of the device:
   ```bash
   cp -r src/* /Volumes/CIRCUITPY/
   ```
3. Safely eject and the device will reboot with the new code

## Configuration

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
            {"cc": 2, "channel": 2},
            {"cc": 3, "channel": 3},
            {"cc": 4, "channel": 4}
        ],
        ...
    ]
}
```

Edit `src/settings.json` to configure CC numbers and MIDI channels for your setup.

## Documentation
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Detailed implementation notes and testing status

## License
See original project for license information.

## Links
- **Original Project**: https://github.com/derrickthomin/Midi-Slider-Cherry
- **Original Author**: https://github.com/derrickthomin
- **Project Writeup**: www.djbajablast.com/post/lumafader68
