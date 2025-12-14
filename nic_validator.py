"""
NIC Validator - Regular Expression Based
=========================================

This module validates Sri Lankan National Identity Card (NIC) numbers using
Regular Expressions (RE) and extracts information from valid NICs.

NIC Formats in Sri Lanka:

1. OLD NIC (used before 2016):
   - Format: 9 digits followed by 'V' or 'X'
   - Example: 931234567V, 800987654X
   - Regex: ^[0-9]{9}[VX]$
   
2. NEW NIC (used from 2016 onwards):
   - Format: 12 digits
   - Example: 199312345678, 200034567890
   - Regex: ^[0-9]{12}$
   
3. COMBINED regex for both formats:
   - Regex: ^(?:[0-9]{9}[VX]|[0-9]{12})$

Information Extraction from NEW NIC:
- First 4 digits: Birth year (e.g., 1993)
- Next 3 digits: Day code (001-366 for males, 501-866 for females)
- Gender: Day code >= 500 → Female, Day code < 500 → Male
"""

import re


class NICValidator:
    """
    NIC Validator using Regular Expressions.
    
    This class provides methods to validate NIC numbers and extract
    information such as birth year and gender.
    """
    
    # Regular Expression Patterns
    OLD_NIC_PATTERN = r'^[0-9]{9}[VX]$'
    NEW_NIC_PATTERN = r'^[0-9]{12}$'
    COMBINED_PATTERN = r'^(?:[0-9]{9}[VX]|[0-9]{12})$'
    
    def __init__(self):
        """Initialize compiled regex patterns for efficiency"""
        self.old_nic_regex = re.compile(self.OLD_NIC_PATTERN, re.IGNORECASE)
        self.new_nic_regex = re.compile(self.NEW_NIC_PATTERN)
        self.combined_regex = re.compile(self.COMBINED_PATTERN, re.IGNORECASE)
    
    def validate_nic(self, nic):
        """
        Validate NIC number using Regular Expressions.
        
        This method checks if the given NIC matches OLD or NEW format
        and returns the validation result.
        
        Args:
            nic (str): NIC number to validate
            
        Returns:
            str: 'VALID OLD NIC', 'VALID NEW NIC', or 'INVALID NIC'
        """
        # Remove any whitespace
        nic = nic.strip()
        
        # Check OLD NIC format: 9 digits + V/X
        if self.old_nic_regex.match(nic):
            return 'VALID OLD NIC'
        
        # Check NEW NIC format: 12 digits
        if self.new_nic_regex.match(nic):
            return 'VALID NEW NIC'
        
        # If neither pattern matches
        return 'INVALID NIC'
    
    def is_valid(self, nic):
        """
        Check if NIC is valid (OLD or NEW format).
        
        Args:
            nic (str): NIC number to check
            
        Returns:
            bool: True if valid, False otherwise
        """
        result = self.validate_nic(nic)
        return 'VALID' in result
    
    def extract_info(self, nic):
        """
        Extract birth year and gender from NEW NIC format.
        
        Information encoding in NEW NIC (12 digits):
        - Positions 0-3: Birth year (YYYY)
        - Positions 4-6: Day code (DDD)
          * 001-366: Male (day of year)
          * 501-866: Female (day of year + 500)
        
        Example: 199923456789
        - Birth year: 1999
        - Day code: 234 (< 500, so Male)
        
        Example: 200056789012
        - Birth year: 2000
        - Day code: 567 (>= 500, so Female, actual day: 567-500=67)
        
        Args:
            nic (str): NIC number (should be validated first)
            
        Returns:
            dict: Dictionary with birth_year, gender, day_code, and other info
                  Returns None if not a valid NEW NIC
        """
        nic = nic.strip()
        
        # Check if it's a valid NEW NIC
        if not self.new_nic_regex.match(nic):
            return None
        
        # Extract birth year (first 4 digits)
        birth_year = int(nic[0:4])
        
        # Extract day code (next 3 digits)
        day_code = int(nic[4:7])
        
        # Determine gender based on day code
        if day_code >= 500:
            gender = 'Female'
            actual_day = day_code - 500
        else:
            gender = 'Male'
            actual_day = day_code
        
        # Validate day code range
        if actual_day < 1 or actual_day > 366:
            # Invalid day code
            return {
                'valid': False,
                'birth_year': birth_year,
                'gender': 'Unknown',
                'day_code': day_code,
                'actual_day': actual_day,
                'error': 'Invalid day code'
            }
        
        return {
            'valid': True,
            'birth_year': birth_year,
            'gender': gender,
            'day_code': day_code,
            'actual_day': actual_day,
            'nic_type': 'NEW NIC'
        }
    
    def get_detailed_validation(self, nic):
        """
        Get detailed validation result with all available information.
        
        Args:
            nic (str): NIC number to validate
            
        Returns:
            dict: Complete validation result with extracted information
        """
        result = {
            'nic': nic.strip(),
            'validation_result': self.validate_nic(nic),
            'is_valid': False,
            'nic_type': None,
            'info': None
        }
        
        validation = result['validation_result']
        result['is_valid'] = validation.startswith('VALID')
        
        if validation == 'VALID OLD NIC':
            result['nic_type'] = 'OLD'
            result['info'] = {
                'format': '9 digits + V/X',
                'note': 'OLD NIC format (pre-2016). Information extraction not available.'
            }
        
        elif validation == 'VALID NEW NIC':
            result['nic_type'] = 'NEW'
            # Extract information
            info = self.extract_info(nic)
            result['info'] = info
        
        else:
            result['nic_type'] = 'INVALID'
            result['info'] = {
                'error': 'NIC does not match OLD or NEW format',
                'expected_formats': [
                    'OLD: 9 digits followed by V or X (e.g., 931234567V)',
                    'NEW: 12 digits (e.g., 199912345678)'
                ]
            }
        
        return result


def validate_nic(nic):
    """
    Convenience function to validate NIC.
    
    Args:
        nic (str): NIC number to validate
        
    Returns:
        str: Validation result
    """
    validator = NICValidator()
    return validator.validate_nic(nic)


def extract_info(nic):
    """
    Convenience function to extract information from NEW NIC.
    
    Args:
        nic (str): NIC number
        
    Returns:
        dict: Extracted information or None
    """
    validator = NICValidator()
    return validator.extract_info(nic)


# Demo and testing
if __name__ == "__main__":
    print("=" * 80)
    print("NIC Validator - Regular Expression Based")
    print("=" * 80)
    
    # Initialize validator
    validator = NICValidator()
    
    # Test cases
    test_nics = [
        "931234567V",      # Valid OLD NIC
        "123456789X",      # Valid OLD NIC
        "931234567Z",      # Invalid OLD NIC (wrong suffix)
        "12345678V",       # Invalid OLD NIC (too short)
        "199923456789",    # Valid NEW NIC (Male)
        "200056789012",    # Valid NEW NIC (Female, day code >= 500)
        "1993A2345678",    # Invalid NEW NIC (contains letter)
        "1234567",         # Invalid (too short)
        "123456789",       # Invalid (no suffix, not 12 digits)
    ]
    
    print("\nRegular Expression Patterns Used:")
    print(f"OLD NIC Pattern: {NICValidator.OLD_NIC_PATTERN}")
    print(f"NEW NIC Pattern: {NICValidator.NEW_NIC_PATTERN}")
    print(f"Combined Pattern: {NICValidator.COMBINED_PATTERN}")
    
    print("\n" + "=" * 80)
    print("Test Results:")
    print("=" * 80)
    
    for nic in test_nics:
        print(f"\n{'─' * 80}")
        result = validator.get_detailed_validation(nic)
        
        print(f"NIC: {result['nic']}")
        print(f"Validation: {result['validation_result']}")
        print(f"Type: {result['nic_type']}")
        
        if result['info']:
            print(f"\nExtracted Information:")
            for key, value in result['info'].items():
                print(f"  {key}: {value}")
    
    print("\n" + "=" * 80)
    print("\nInformation Extraction Examples:")
    print("=" * 80)
    
    # Demonstrate information extraction
    new_nics = [
        "199923456789",   # 1999, day 234 (Male)
        "200056789012",   # 2000, day 567 (Female, actual day 67)
        "199812345678",   # 1998, day 123 (Male)
    ]
    
    for nic in new_nics:
        print(f"\nNIC: {nic}")
        info = validator.extract_info(nic)
        if info and info['valid']:
            print(f"  Birth Year: {info['birth_year']}")
            print(f"  Gender: {info['gender']}")
            print(f"  Day Code: {info['day_code']}")
            print(f"  Actual Day of Year: {info['actual_day']}")
