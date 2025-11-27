import adafruit_midi
from adafruit_midi.control_change import ControlChange
import busio
import board
import usb_midi

MIDI_AUX_TX_PIN = board.GP16
MIDI_AUX_RX_PIN = board.GP17

class MidiManager:
    """
    Manages sending and tracking MIDI CC messages over both USB and TRS MIDI.
    """

    def __init__(self):
        # Initialize last known CC values as dict: {(cc, channel): value}
        # Default value is 16 for any new (cc, channel) combination
        self.last_cc_values_sent = {}
        self.default_cc_value = 16

        # Set up the UART and MIDI interfaces
        uart = busio.UART(
            MIDI_AUX_TX_PIN,
            MIDI_AUX_RX_PIN,
            baudrate=31250,
            timeout=0.001
        )
        # Initialize with default channel 0 (MIDI channel 1), will be changed dynamically
        self.midi = adafruit_midi.MIDI(midi_out=usb_midi.ports[1], out_channel=0)
        self.trs_midi = adafruit_midi.MIDI(
            midi_in=uart,
            midi_out=uart,
            in_channel=0,
            out_channel=0,
            debug=False,
        )

    def has_cc_value_changed(self, cc_number, channel, cc_value):
        """
        Checks whether the given CC number's value differs from the last value sent on this channel.
        
        Args:
            cc_number (int): CC number (0-127)
            channel (int): MIDI channel (1-16)
            cc_value (int): CC value to check
        
        Returns:
            bool: True if value has changed, False otherwise
        """
        key = (cc_number, channel)
        last_value = self.last_cc_values_sent.get(key, self.default_cc_value)
        return cc_value != last_value

    def send_cc(self, cc_channel_list, cc_value):
        """
        Sends Control Change messages for all given (CC, channel) pairs, but only if values changed.
        
        Args:
            cc_channel_list: List of tuples [(cc_number, channel), ...]
            cc_value: The CC value to send (0-127)
        """
        for cc_number, channel in cc_channel_list:
            if self.has_cc_value_changed(cc_number, channel, cc_value):
                key = (cc_number, channel)
                self.last_cc_values_sent[key] = cc_value
                print(f"Sending CC {cc_number} on channel {channel} with value {cc_value}")
                
                # Convert channel 1-16 to 0-15 for adafruit_midi
                midi_channel = channel - 1
                
                # Set channel dynamically before sending
                self.midi.out_channel = midi_channel
                self.trs_midi.out_channel = midi_channel
                
                # Create and send the message
                cc_msg = ControlChange(cc_number, cc_value)
                self.midi.send(cc_msg)
                self.trs_midi.send(cc_msg)

    def get_last_cc_value_sent(self, cc_number, channel):
        """
        Retrieves the last CC value sent for a specified CC number and channel.

        Args:
            cc_number (int): CC number to look up (0-127)
            channel (int): MIDI channel (1-16)

        Returns:
            int: The last CC value sent for that CC number/channel combination.
        """
        key = (cc_number, channel)
        return self.last_cc_values_sent.get(key, self.default_cc_value)

# Instantiate the global MidiManager
midi_manager = MidiManager()
