import json
import os

class Settings:
    """
    Handles reading and validating settings from a JSON file.
    Provides default values if the settings file doesn't exist or contains invalid data.
    """
    
    # Default CC bank settings
    DEFAULT_GLOBAL_CC_BANK = [
        {"cc": 0, "channel": 1},
        {"cc": 1, "channel": 1},
        {"cc": 2, "channel": 1},
        {"cc": 3, "channel": 1}
    ]
    DEFAULT_CC_BANKS_1 = [
        [{"cc": 4, "channel": 1}, {"cc": 5, "channel": 1}, {"cc": 6, "channel": 1}, {"cc": 7, "channel": 1}],
        [{"cc": 8, "channel": 1}, {"cc": 9, "channel": 1}, {"cc": 10, "channel": 1}, {"cc": 11, "channel": 1}],
        [{"cc": 12, "channel": 1}, {"cc": 13, "channel": 1}, {"cc": 14, "channel": 1}, {"cc": 15, "channel": 1}],
        [{"cc": 16, "channel": 1}, {"cc": 17, "channel": 1}, {"cc": 18, "channel": 1}, {"cc": 19, "channel": 1}]
    ]
    DEFAULT_CC_BANKS_2 = [
        [{"cc": 20, "channel": 1}, {"cc": 21, "channel": 1}, {"cc": 22, "channel": 1}, {"cc": 23, "channel": 1}],
        [{"cc": 24, "channel": 1}, {"cc": 25, "channel": 1}, {"cc": 26, "channel": 1}, {"cc": 27, "channel": 1}],
        [{"cc": 28, "channel": 1}, {"cc": 29, "channel": 1}, {"cc": 30, "channel": 1}, {"cc": 31, "channel": 1}],
        [{"cc": 32, "channel": 1}, {"cc": 33, "channel": 1}, {"cc": 34, "channel": 1}, {"cc": 35, "channel": 1}]
    ]
    DEFAULT_CC_BANKS_3 = [
        [{"cc": 36, "channel": 1}, {"cc": 37, "channel": 1}, {"cc": 38, "channel": 1}, {"cc": 39, "channel": 1}],
        [{"cc": 40, "channel": 1}, {"cc": 41, "channel": 1}, {"cc": 42, "channel": 1}, {"cc": 43, "channel": 1}],
        [{"cc": 44, "channel": 1}, {"cc": 45, "channel": 1}, {"cc": 46, "channel": 1}, {"cc": 47, "channel": 1}],
        [{"cc": 48, "channel": 1}, {"cc": 49, "channel": 1}, {"cc": 50, "channel": 1}, {"cc": 51, "channel": 1}]
    ]
    DEFAULT_CC_BANKS_4 = [
        [{"cc": 52, "channel": 1}, {"cc": 53, "channel": 1}, {"cc": 54, "channel": 1}, {"cc": 55, "channel": 1}],
        [{"cc": 56, "channel": 1}, {"cc": 57, "channel": 1}, {"cc": 58, "channel": 1}, {"cc": 59, "channel": 1}],
        [{"cc": 60, "channel": 1}, {"cc": 61, "channel": 1}, {"cc": 62, "channel": 1}, {"cc": 63, "channel": 1}],
        [{"cc": 64, "channel": 1}, {"cc": 65, "channel": 1}, {"cc": 66, "channel": 1}, {"cc": 67, "channel": 1}]
    ]
    
    def __init__(self, settings_path="settings.json"):
        """
        Initialize Settings with path to settings file.
        
        Args:
            settings_path (str): Path to settings JSON file
        """
        self.settings_path = settings_path
        self.settings = {}
        self.load_settings()
        
    def load_settings(self):
        """
        Load settings from JSON file. If file doesn't exist or is invalid,
        use default values and create a new settings file.
        """
        try:
   
            with open(self.settings_path, 'r') as f:
                self.settings = json.load(f)
            
            # Validate the loaded settings
            if not self._validate_settings():
                print("Invalid settings in file. Using defaults.")
                self._use_defaults()
                #self._save_settings()
                
        except Exception as e:
            # Using a general Exception instead of specific JSONDecodeError
            print(f"Error loading settings: {str(e)}. Using defaults.")
            self._use_defaults()
            #self._save_settings()
    
    def _validate_settings(self):
        """
        Validate the loaded settings to ensure they have the correct structure.
        
        Returns:
            bool: True if valid, False otherwise
        """
        # Check if required keys exist
        required_keys = [
            "GLOBAL_CC_BANK", 
            "CC_BANKS_1", 
            "CC_BANKS_2", 
            "CC_BANKS_3", 
            "CC_BANKS_4"
        ]
        
        for key in required_keys:
            if key not in self.settings:
                print(f"Missing required setting: {key}")
                return False
        
        # Validate GLOBAL_CC_BANK (list of 4 integers between 0-127)
        if not self._validate_cc_list(self.settings["GLOBAL_CC_BANK"], 4):
            return False
            
        # Validate CC_BANKS (4x4 arrays of integers between 0-127)
        for bank_key in ["CC_BANKS_1", "CC_BANKS_2", "CC_BANKS_3", "CC_BANKS_4"]:
            if not self._validate_cc_banks(self.settings[bank_key]):
                return False
                
        return True
    
    def _validate_cc_list(self, cc_list, expected_length):
        """
        Validate a list of CC/channel objects.
        
        Args:
            cc_list: The list to validate (list of dicts with 'cc' and 'channel')
            expected_length: Expected length of the list
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not isinstance(cc_list, list) or len(cc_list) != expected_length:
            print(f"CC list must be a list of {expected_length} objects")
            return False
            
        for item in cc_list:
            if not isinstance(item, dict):
                print(f"Invalid CC item type: {type(item)}. Must be a dict with 'cc' and 'channel' keys")
                return False
            
            if 'cc' not in item or 'channel' not in item:
                print(f"CC item must have 'cc' and 'channel' keys: {item}")
                return False
            
            cc_value = item['cc']
            channel_value = item['channel']
            
            if not isinstance(cc_value, int) or cc_value < 0 or cc_value > 127:
                print(f"Invalid CC value: {cc_value}. Must be an integer between 0-127")
                return False
            
            if not isinstance(channel_value, int) or channel_value < 1 or channel_value > 16:
                print(f"Invalid channel value: {channel_value}. Must be an integer between 1-16")
                return False
                
        return True
    
    def _validate_cc_banks(self, banks):
        """
        Validate a 4x4 array of CC banks.
        
        Args:
            banks: The banks to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not isinstance(banks, list) or len(banks) != 4:
            print("CC banks must be a list of 4 lists")
            return False
            
        for bank in banks:
            if not self._validate_cc_list(bank, 4):
                return False
                
        return True
    
    def _use_defaults(self):
        """Set settings to default values."""
        self.settings = {
            "GLOBAL_CC_BANK": self.DEFAULT_GLOBAL_CC_BANK,
            "CC_BANKS_1": self.DEFAULT_CC_BANKS_1,
            "CC_BANKS_2": self.DEFAULT_CC_BANKS_2,
            "CC_BANKS_3": self.DEFAULT_CC_BANKS_3,
            "CC_BANKS_4": self.DEFAULT_CC_BANKS_4
        }
    
    def _save_settings(self):
        """Save current settings to JSON file."""
        try:
            with open(self.settings_path, 'w') as f:
                json.dump(self.settings, f, indent=4)
        except Exception as e:
            print(f"Error saving settings: {str(e)}")
    
    def get_global_cc_bank(self):
        """Get the global CC bank settings."""
        return self.settings["GLOBAL_CC_BANK"]
    
    def get_cc_banks_1(self):
        """Get the CC banks 1 settings."""
        return self.settings["CC_BANKS_1"]
    
    def get_cc_banks_2(self):
        """Get the CC banks 2 settings."""
        return self.settings["CC_BANKS_2"]
    
    def get_cc_banks_3(self):
        """Get the CC banks 3 settings."""
        return self.settings["CC_BANKS_3"]
    
    def get_cc_banks_4(self):
        """Get the CC banks 4 settings."""
        return self.settings["CC_BANKS_4"]
    
    def get_all_cc_bank_groups(self):
        """Get all CC bank groups as a list."""
        return [
            self.settings["CC_BANKS_1"],
            self.settings["CC_BANKS_2"],
            self.settings["CC_BANKS_3"],
            self.settings["CC_BANKS_4"]
        ]

# Create a singleton instance
settings = Settings()