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

## Documentation
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and changes
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Detailed implementation notes
- **[DEPLOYMENT_INSTRUCTIONS.md](DEPLOYMENT_INSTRUCTIONS.md)** - Deployment guide
- **[PROJECT_CONTEXT.md](PROJECT_CONTEXT.md)** - Architecture documentation

## License
See original project for license information.

## Links
- **Original Project**: https://github.com/derrickthomin/Midi-Slider-Cherry
- **Original Author**: https://github.com/derrickthomin
- **Project Writeup**: www.djbajablast.com/post/lumafader68
