"""
Automated Test Runner for NIC Validator
========================================

This script runs comprehensive tests on the NIC validator using
predefined test cases to ensure both RE and DFA implementations
work correctly.

Test Categories:
1. Valid OLD NIC tests
2. Valid NEW NIC tests
3. Invalid NIC tests (various error conditions)
4. Information extraction tests
5. DFA simulation tests

Usage:
    python run_tests.py
"""

import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nic_validator import NICValidator
from dfa_validator import validate_nic_with_dfa


class TestRunner:
    """Test runner for NIC validation system"""
    
    def __init__(self):
        self.validator = NICValidator()
        self.passed = 0
        self.failed = 0
        self.test_results = []
    
    def test_case(self, nic, expected_result, test_name):
        """
        Run a single test case.
        
        Args:
            nic: NIC number to test
            expected_result: Expected validation result
            test_name: Name/description of the test
        """
        result = self.validator.validate_nic(nic)
        passed = result == expected_result
        
        if passed:
            self.passed += 1
            status = "✓ PASS"
        else:
            self.failed += 1
            status = "✗ FAIL"
        
        self.test_results.append({
            'name': test_name,
            'nic': nic,
            'expected': expected_result,
            'actual': result,
            'status': status,
            'passed': passed
        })
        
        return passed
    
    def run_all_tests(self):
        """Run all test cases"""
        print("=" * 80)
        print("NIC VALIDATOR - AUTOMATED TEST SUITE")
        print("=" * 80)
        print()
        
        # Test Category 1: Valid OLD NIC
        print("=" * 80)
        print("TEST CATEGORY 1: Valid OLD NIC (9 digits + V/X)")
        print("=" * 80)
        
        old_nic_tests = [
            ("931234567V", "VALID OLD NIC", "Standard OLD NIC with V"),
            ("123456789X", "VALID OLD NIC", "Standard OLD NIC with X"),
            ("800987654V", "VALID OLD NIC", "OLD NIC starting with 8"),
            ("751234567X", "VALID OLD NIC", "OLD NIC starting with 7"),
            ("650123456V", "VALID OLD NIC", "OLD NIC starting with 6"),
            ("931234567v", "VALID OLD NIC", "OLD NIC with lowercase v"),
            ("123456789x", "VALID OLD NIC", "OLD NIC with lowercase x"),
        ]
        
        for nic, expected, name in old_nic_tests:
            self.test_case(nic, expected, name)
        
        # Test Category 2: Valid NEW NIC
        print("\n" + "=" * 80)
        print("TEST CATEGORY 2: Valid NEW NIC (12 digits)")
        print("=" * 80)
        
        new_nic_tests = [
            ("199923456789", "VALID NEW NIC", "NEW NIC from 1999"),
            ("200034567890", "VALID NEW NIC", "NEW NIC from 2000"),
            ("199812345678", "VALID NEW NIC", "NEW NIC from 1998"),
            ("200156712345", "VALID NEW NIC", "NEW NIC with day code 567 (Female)"),
            ("198723456789", "VALID NEW NIC", "NEW NIC from 1987"),
        ]
        
        for nic, expected, name in new_nic_tests:
            self.test_case(nic, expected, name)
        
        # Test Category 3: Invalid NIC - Wrong suffix
        print("\n" + "=" * 80)
        print("TEST CATEGORY 3: Invalid NIC - Wrong Suffix")
        print("=" * 80)
        
        invalid_suffix_tests = [
            ("931234567Z", "INVALID NIC", "Wrong suffix Z"),
            ("123456789Y", "INVALID NIC", "Wrong suffix Y"),
            ("800987654A", "INVALID NIC", "Wrong suffix A"),
        ]
        
        for nic, expected, name in invalid_suffix_tests:
            self.test_case(nic, expected, name)
        
        # Test Category 4: Invalid NIC - Wrong length
        print("\n" + "=" * 80)
        print("TEST CATEGORY 4: Invalid NIC - Wrong Length")
        print("=" * 80)
        
        invalid_length_tests = [
            ("12345678V", "INVALID NIC", "Only 8 digits + V"),
            ("1234567890V", "INVALID NIC", "10 digits + V"),
            ("123V", "INVALID NIC", "Only 3 digits + V"),
            ("12345678901", "INVALID NIC", "Only 11 digits"),
            ("1234567890123", "INVALID NIC", "13 digits"),
            ("123456789", "INVALID NIC", "Only 9 digits"),
        ]
        
        for nic, expected, name in invalid_length_tests:
            self.test_case(nic, expected, name)
        
        # Test Category 5: Invalid NIC - Contains letters
        print("\n" + "=" * 80)
        print("TEST CATEGORY 5: Invalid NIC - Contains Letters")
        print("=" * 80)
        
        invalid_letters_tests = [
            ("1993A2345678", "INVALID NIC", "Letter A in position 4"),
            ("199923B56789", "INVALID NIC", "Letter B in position 6"),
            ("20001234567A", "INVALID NIC", "Letter A at end"),
        ]
        
        for nic, expected, name in invalid_letters_tests:
            self.test_case(nic, expected, name)
        
        # Test Category 6: Edge cases
        print("\n" + "=" * 80)
        print("TEST CATEGORY 6: Edge Cases")
        print("=" * 80)
        
        edge_case_tests = [
            ("000000000V", "VALID OLD NIC", "All zeros + V"),
            ("999999999X", "VALID OLD NIC", "All nines + X"),
            ("000000000000", "VALID NEW NIC", "All zeros (12 digits)"),
            ("999999999999", "VALID NEW NIC", "All nines (12 digits)"),
        ]
        
        for nic, expected, name in edge_case_tests:
            self.test_case(nic, expected, name)
        
        # Print summary
        self.print_summary()
        
        # Test information extraction
        self.test_info_extraction()
        
        # Test DFA simulation
        self.test_dfa_simulation()
    
    def print_summary(self):
        """Print test results summary"""
        print("\n" + "=" * 80)
        print("TEST RESULTS SUMMARY")
        print("=" * 80)
        
        for result in self.test_results:
            print(f"{result['status']} | {result['name']}")
            print(f"     NIC: {result['nic']}")
            print(f"     Expected: {result['expected']}")
            print(f"     Actual:   {result['actual']}")
            if not result['passed']:
                print(f"     >>> MISMATCH DETECTED <<<")
            print()
        
        total = self.passed + self.failed
        pass_rate = (self.passed / total * 100) if total > 0 else 0
        
        print("=" * 80)
        print(f"TOTAL TESTS:  {total}")
        print(f"PASSED:       {self.passed} ✓")
        print(f"FAILED:       {self.failed} ✗")
        print(f"PASS RATE:    {pass_rate:.1f}%")
        print("=" * 80)
    
    def test_info_extraction(self):
        """Test information extraction from NEW NIC"""
        print("\n" + "=" * 80)
        print("INFORMATION EXTRACTION TESTS")
        print("=" * 80)
        
        test_cases = [
            ("199923456789", 1999, "Male", 234),
            ("200056789012", 2000, "Female", 567),
            ("199812345678", 1998, "Male", 123),
            ("200112312345", 2001, "Male", 123),
            ("200561234567", 2005, "Female", 612),
        ]
        
        for nic, expected_year, expected_gender, expected_day_code in test_cases:
            info = self.validator.extract_info(nic)
            
            print(f"\nNIC: {nic}")
            if info and info['valid']:
                print(f"  Birth Year:  {info['birth_year']} (Expected: {expected_year})")
                print(f"  Gender:      {info['gender']} (Expected: {expected_gender})")
                print(f"  Day Code:    {info['day_code']} (Expected: {expected_day_code})")
                print(f"  Actual Day:  {info['actual_day']}")
                
                # Verify
                if (info['birth_year'] == expected_year and 
                    info['gender'] == expected_gender and 
                    info['day_code'] == expected_day_code):
                    print(f"  Status: ✓ PASS")
                else:
                    print(f"  Status: ✗ FAIL")
            else:
                print(f"  Status: ✗ FAIL - Could not extract information")
    
    def test_dfa_simulation(self):
        """Test DFA simulation"""
        print("\n" + "=" * 80)
        print("DFA SIMULATION TESTS")
        print("=" * 80)
        
        test_cases = [
            ("931234567V", True, "OLD_NIC_DFA"),
            ("199923456789", True, "NEW_NIC_DFA"),
            ("931234567Z", False, "OLD_NIC_DFA"),
            ("1993A2345678", False, "NEW_NIC_DFA"),
        ]
        
        for nic, expected_valid, expected_dfa in test_cases:
            result = validate_nic_with_dfa(nic)
            
            print(f"\nNIC: {nic}")
            print(f"  DFA Used:    {result['dfa_used']} (Expected: {expected_dfa})")
            print(f"  Valid:       {result['valid']} (Expected: {expected_valid})")
            print(f"  Result Type: {result['type']}")
            
            if result['valid'] == expected_valid and (result['dfa_used'] == expected_dfa or result['dfa_used'] == 'NONE'):
                print(f"  Status: ✓ PASS")
            else:
                print(f"  Status: ✗ FAIL")
            
            # Show first few transitions
            print(f"  Transitions (first 5):")
            for i, transition in enumerate(result['transitions'][:5]):
                print(f"    {transition}")


def main():
    """Main function to run all tests"""
    runner = TestRunner()
    runner.run_all_tests()
    
    # Exit with appropriate code
    sys.exit(0 if runner.failed == 0 else 1)


if __name__ == "__main__":
    main()
