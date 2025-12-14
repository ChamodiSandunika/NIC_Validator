"""
DFA-based NIC Validator
=======================

This module implements Deterministic Finite Automaton (DFA) for validating 
Sri Lankan National Identity Card (NIC) numbers.

Two DFA implementations:
1. OLD NIC DFA: Validates 9 digits followed by 'V' or 'X'
2. NEW NIC DFA: Validates exactly 12 digits

Each DFA simulates state transitions step-by-step and provides detailed
explanation of the validation process.
"""


class DFA_OldNIC:
    """
    Deterministic Finite Automaton for OLD NIC format validation.
    
    Format: 9 digits followed by 'V' or 'X'
    Example: 931234567V, 123456789X
    
    States:
    - q0: Initial state (start)
    - q1 to q9: States after reading 1-9 digits
    - q_accept: Accept state (valid NIC)
    - q_reject: Reject state (invalid NIC)
    
    Transition Function:
    δ(qi, digit) = qi+1 for i = 0 to 8
    δ(q9, 'V' or 'X') = q_accept
    δ(any state, invalid input) = q_reject
    """
    
    def __init__(self):
        self.states = ['q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 'q9', 'q_accept', 'q_reject']
        self.current_state = 'q0'
        self.transitions_log = []  # Store transition history
        
    def reset(self):
        """Reset DFA to initial state"""
        self.current_state = 'q0'
        self.transitions_log = []
    
    def transition(self, char):
        """
        Perform state transition based on input character.
        
        Args:
            char (str): Input character (digit or letter)
            
        Returns:
            str: New state after transition
        """
        old_state = self.current_state
        
        # If already in reject state, stay in reject
        if self.current_state == 'q_reject':
            self.transitions_log.append(f"δ({old_state}, {char}(REJECT)) = {self.current_state}")
            return self.current_state
        
        # If in accept state, any additional input leads to reject
        if self.current_state == 'q_accept':
            self.current_state = 'q_reject'
            self.transitions_log.append(f"δ({old_state}, {char}(Extra character after valid NIC)) = {self.current_state}")
            return self.current_state
        
        # States q0 to q8: Accept digits only
        if self.current_state in ['q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8']:
            if char.isdigit():
                state_num = int(self.current_state[1]) if self.current_state != 'q0' else 0
                self.current_state = f'q{state_num + 1}'
                self.transitions_log.append(f"δ({old_state}, {char}(digit)) = {self.current_state}")
            else:
                self.current_state = 'q_reject'
                self.transitions_log.append(f"δ({old_state}, {char}(Expected digit)) = {self.current_state}")
        
        # State q9: Accept only 'V' or 'X'
        elif self.current_state == 'q9':
            if char.upper() in ['V', 'X']:
                self.current_state = 'q_accept'
                self.transitions_log.append(f"δ({old_state}, {char}(Valid suffix)) = {self.current_state}")
            else:
                self.current_state = 'q_reject'
                self.transitions_log.append(f"δ({old_state}, {char}(Expected 'V' or 'X')) = {self.current_state}")
        
        return self.current_state
    
    def validate(self, nic):
        """
        Validate OLD NIC using DFA simulation.
        
        Args:
            nic (str): NIC number to validate
            
        Returns:
            tuple: (is_valid, transition_log)
        """
        self.reset()
        
        self.transitions_log.append(f"Starting DFA for OLD NIC validation")
        self.transitions_log.append(f"Input: {nic}")
        self.transitions_log.append(f"Initial state: {self.current_state}")
        self.transitions_log.append("")
        
        # Process each character
        for i, char in enumerate(nic):
            self.transition(char)
        
        # Check if input length is exactly 10
        if len(nic) != 10:
            if self.current_state != 'q_reject':
                self.current_state = 'q_reject'
                self.transitions_log.append(f"\nLength check: Expected 10 characters, got {len(nic)} --> REJECT")
        
        # Final state check
        is_valid = self.current_state == 'q_accept'
        self.transitions_log.append("")
        self.transitions_log.append(f"Final state: {self.current_state}")
        self.transitions_log.append(f"Result: {'ACCEPTED' if is_valid else 'REJECTED'}")
        
        return is_valid, self.transitions_log


class DFA_NewNIC:
    """
    Deterministic Finite Automaton for NEW NIC format validation.
    
    Format: Exactly 12 digits
    Example: 199923456789, 200034567890
    
    States:
    - q0: Initial state
    - q1 to q12: States after reading 1-12 digits
    - q_accept: Accept state (exactly 12 digits)
    - q_reject: Reject state (invalid input)
    
    Transition Function:
    δ(qi, digit) = qi+1 for i = 0 to 11
    δ(q12, any) = q_reject (no more input allowed)
    δ(any state, non-digit) = q_reject
    """
    
    def __init__(self):
        self.states = ['q0'] + [f'q{i}' for i in range(1, 13)] + ['q_accept', 'q_reject']
        self.current_state = 'q0'
        self.transitions_log = []
        
    def reset(self):
        """Reset DFA to initial state"""
        self.current_state = 'q0'
        self.transitions_log = []
    
    def transition(self, char):
        """
        Perform state transition based on input character.
        
        Args:
            char (str): Input character (should be digit)
            
        Returns:
            str: New state after transition
        """
        old_state = self.current_state
        
        # If already in reject state, stay in reject
        if self.current_state == 'q_reject':
            self.transitions_log.append(f"δ({old_state}, {char}(REJECT)) = {self.current_state}")
            return self.current_state
        
        # If in accept state, any additional input leads to reject
        if self.current_state == 'q_accept':
            self.current_state = 'q_reject'
            self.transitions_log.append(f"δ({old_state}, {char}(Extra character)) = {self.current_state}")
            return self.current_state
        
        # States q0 to q11: Accept digits only
        if self.current_state in [f'q{i}' for i in range(12)] or self.current_state == 'q0':
            if char.isdigit():
                state_num = int(self.current_state[1:]) if self.current_state != 'q0' else 0
                next_state = f'q{state_num + 1}'
                
                # If we've read 12 digits, go to accept state
                if next_state == 'q12':
                    self.current_state = 'q_accept'
                    self.transitions_log.append(f"δ({old_state}, {char}(digit #{state_num + 1})) = {self.current_state}")
                else:
                    self.current_state = next_state
                    self.transitions_log.append(f"δ({old_state}, {char}(digit #{state_num + 1})) = {self.current_state}")
            else:
                self.current_state = 'q_reject'
                self.transitions_log.append(f"δ({old_state}, {char}(Expected digit, got '{char}')) = {self.current_state}")
        
        return self.current_state
    
    def validate(self, nic):
        """
        Validate NEW NIC using DFA simulation.
        
        Args:
            nic (str): NIC number to validate
            
        Returns:
            tuple: (is_valid, transition_log)
        """
        self.reset()
        
        self.transitions_log.append(f"Starting DFA for NEW NIC validation")
        self.transitions_log.append(f"Input: {nic}")
        self.transitions_log.append(f"Initial state: {self.current_state}")
        self.transitions_log.append("")
        
        # Process each character
        for char in nic:
            self.transition(char)
        
        # Check if we reached accept state (exactly 12 digits)
        if self.current_state != 'q_accept' and self.current_state != 'q_reject':
            self.current_state = 'q_reject'
            self.transitions_log.append(f"\nIncomplete: Expected 12 digits, got {len(nic)} --> REJECT")
        
        # Final state check
        is_valid = self.current_state == 'q_accept'
        self.transitions_log.append("")
        self.transitions_log.append(f"Final state: {self.current_state}")
        self.transitions_log.append(f"Result: {'ACCEPTED' if is_valid else 'REJECTED'}")
        
        return is_valid, self.transitions_log


def validate_nic_with_dfa(nic):
    """
    Validate NIC using appropriate DFA based on length.
    
    This function determines which DFA to use and performs validation.
    
    Args:
        nic (str): NIC number to validate
        
    Returns:
        dict: Validation result with DFA simulation details
    """
    result = {
        'nic': nic,
        'valid': False,
        'type': 'INVALID',
        'dfa_used': None,
        'transitions': []
    }
    
    # Determine which DFA to use based on length
    if len(nic) == 10:
        # Try OLD NIC DFA
        dfa = DFA_OldNIC()
        is_valid, transitions = dfa.validate(nic)
        result['dfa_used'] = 'OLD_NIC_DFA'
        result['valid'] = is_valid
        result['type'] = 'VALID OLD NIC' if is_valid else 'INVALID'
        result['transitions'] = transitions
        
    elif len(nic) == 12:
        # Try NEW NIC DFA
        dfa = DFA_NewNIC()
        is_valid, transitions = dfa.validate(nic)
        result['dfa_used'] = 'NEW_NIC_DFA'
        result['valid'] = is_valid
        result['type'] = 'VALID NEW NIC' if is_valid else 'INVALID'
        result['transitions'] = transitions
        
    else:
        # Invalid length
        result['dfa_used'] = 'NONE'
        result['type'] = 'INVALID'
        result['transitions'] = [
            f"Input: {nic}",
            f"Length: {len(nic)}",
            "Expected: 10 characters (OLD NIC) or 12 characters (NEW NIC)",
            "Result: REJECTED (Invalid length)"
        ]
    
    return result


# Demo function for testing
if __name__ == "__main__":
    print("=" * 70)
    print("DFA-based NIC Validator - Demo")
    print("=" * 70)
    
    test_cases = [
        "931234567V",    # Valid OLD NIC
        "123456789X",    # Valid OLD NIC
        "931234567Z",    # Invalid OLD NIC (wrong suffix)
        "12345678V",     # Invalid OLD NIC (too short)
        "199923456789",  # Valid NEW NIC
        "200034567890",  # Valid NEW NIC
        "1993A2345678",  # Invalid NEW NIC (contains letter)
        "12345678901",   # Invalid NEW NIC (only 11 digits)
    ]
    
    for nic in test_cases:
        print(f"\n{'=' * 70}")
        result = validate_nic_with_dfa(nic)
        print(f"\nNIC: {result['nic']}")
        print(f"DFA Used: {result['dfa_used']}")
        print(f"Result: {result['type']}")
        print(f"\nTransition Log:")
        print("-" * 70)
        for log in result['transitions']:
            print(log)
