# NIC Validator – DFA & RE Based Sri Lankan NIC Verification System

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

A comprehensive validation system for Sri Lankan National Identity Card (NIC) numbers, built using **Regular Expressions** and **Deterministic Finite Automaton (DFA)** theory. This project includes a Python implementation with a Flask web interface, making it both educational and practical.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [NIC Formats](#nic-formats)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Automaton Theory](#automaton-theory)
- [Regular Expressions](#regular-expressions)
- [Information Extraction](#information-extraction)
- [Testing](#testing)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project was developed as an **Automata Theory and Formal Languages** assignment to demonstrate practical applications of:

- **Regular Expressions (RE)** for pattern matching
- **Deterministic Finite Automaton (DFA)** for state-based validation
- **Flask web framework** for user interface
- **Python programming** for implementation

The system validates both **OLD** (pre-2016) and **NEW** (post-2016) Sri Lankan NIC formats, extracts information from valid NICs, and provides detailed DFA simulation logs.

---

## ✨ Features

- ✅ **Dual Format Support**: Validates both OLD and NEW NIC formats
- 🤖 **DFA Implementation**: Complete state machine simulation with transition logging
- 🔍 **Regular Expression Validation**: Pattern-based validation using regex
- 📊 **Information Extraction**: Extract birth year and gender from NEW NIC
- 🌐 **Web Interface**: Clean and modern Flask-based UI
- 🧪 **Comprehensive Testing**: Automated test suite with 30+ test cases
- 📝 **Detailed Documentation**: Comments and explanations throughout the code
- 🎨 **Responsive Design**: Mobile-friendly web interface

---

## 🆔 NIC Formats

### OLD NIC Format (Pre-2016)

**Format**: 9 digits followed by 'V' or 'X'

**Examples**:
- `931234567V`
- `800987654X`

**Regular Expression**: `^[0-9]{9}[VX]$`

**Usage**: This format was used until 2016. The 9 digits encode birth year, day of year, and a serial number.

---

### NEW NIC Format (Post-2016)

**Format**: 12 digits (all numeric)

**Examples**:
- `199923456789`
- `200056789012`

**Regular Expression**: `^[0-9]{12}$`

**Structure**:
- **Positions 0-3**: Birth year (YYYY)
- **Positions 4-6**: Day code (DDD)
  - `001-366`: Male (day of year)
  - `501-866`: Female (day of year + 500)
- **Positions 7-11**: Serial number

**Usage**: Introduced in 2016, this format provides better structure and clarity.

---

### Combined Regular Expression

To validate both formats in a single pattern:

```regex
^(?:[0-9]{9}[VX]|[0-9]{12})$
```

This uses alternation to match either format.

---

## 📁 Project Structure

```
NIC-Validator/
│
├── app.py                    # Flask web application
├── nic_validator.py          # Regular Expression-based validator
├── dfa_validator.py          # DFA-based validator
│
├── templates/
│   └── index.html            # Web interface HTML
│
├── static/
│   └── styles.css            # CSS styling
│
├── tests/
│   ├── test_inputs.txt       # Test case data
│   └── run_tests.py          # Automated test runner
│
└── README.md                 # This file
```

---

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
# If using Git
git clone <repository-url>
cd NIC-Validator

# Or simply extract the ZIP file and navigate to the folder
cd NIC-Validator
```

### Step 2: Install Dependencies

```bash
pip install flask
```

That's it! The project only requires Flask as an external dependency.

---

## 💻 Usage

### Running the Web Application

1. **Start the Flask server**:

```bash
python app.py
```

2. **Open your browser** and navigate to:

```
http://localhost:5000
```

3. **Enter a NIC number** in the input field and click "Validate NIC"

4. **View results** including:
   - Validation status (VALID/INVALID)
   - NIC type (OLD/NEW)
   - Extracted information (for NEW NIC)
   - DFA simulation transitions

### Running the Test Suite

Execute the automated test runner:

```bash
python tests/run_tests.py
```

This will run 30+ test cases covering:
- Valid OLD NIC formats
- Valid NEW NIC formats
- Invalid NICs (various error conditions)
- Information extraction
- DFA simulation

### Using the Modules Directly

#### Regular Expression Validator

```python
from nic_validator import NICValidator

validator = NICValidator()

# Validate a NIC
result = validator.validate_nic("931234567V")
print(result)  # Output: VALID OLD NIC

# Extract information from NEW NIC
info = validator.extract_info("199923456789")
print(info['birth_year'])  # Output: 1999
print(info['gender'])       # Output: Male
```

#### DFA Validator

```python
from dfa_validator import validate_nic_with_dfa

# Validate with DFA
result = validate_nic_with_dfa("199923456789")
print(result['valid'])      # Output: True
print(result['type'])       # Output: VALID NEW NIC
print(result['dfa_used'])   # Output: NEW_NIC_DFA

# View transition log
for transition in result['transitions']:
    print(transition)
```

---

## 🤖 Automaton Theory

### OLD NIC DFA

The OLD NIC validator uses a **Deterministic Finite Automaton** with the following structure:

**States**:
- `q0`: Initial state
- `q1` to `q9`: States after reading 1-9 digits
- `q_accept`: Accept state (valid NIC)
- `q_reject`: Reject state (invalid NIC)

**Transition Function δ**:
- δ(q0, digit) = q1
- δ(q1, digit) = q2
- ...
- δ(q8, digit) = q9
- δ(q9, 'V' or 'X') = q_accept
- δ(any state, invalid input) = q_reject

**Example Transitions for "931234567V"**:

```
q0 --[9 (digit)]--> q1
q1 --[3 (digit)]--> q2
q2 --[1 (digit)]--> q3
q3 --[2 (digit)]--> q4
q4 --[3 (digit)]--> q5
q5 --[4 (digit)]--> q6
q6 --[5 (digit)]--> q7
q7 --[6 (digit)]--> q8
q8 --[7 (digit)]--> q9
q9 --[V (valid suffix)]--> q_accept
Result: ACCEPTED
```

### NEW NIC DFA

The NEW NIC validator uses a DFA that accepts exactly 12 digits:

**States**:
- `q0`: Initial state
- `q1` to `q11`: States after reading 1-11 digits
- `q_accept`: Accept state (exactly 12 digits read)
- `q_reject`: Reject state

**Transition Function δ**:
- δ(qi, digit) = qi+1 for i = 0 to 11
- δ(q11, digit) = q_accept (after 12th digit)
- δ(any state, non-digit) = q_reject

---

## 🔍 Regular Expressions

### Pattern Breakdown

#### OLD NIC Pattern: `^[0-9]{9}[VX]$`

- `^` - Start of string
- `[0-9]{9}` - Exactly 9 digits
- `[VX]` - Either 'V' or 'X' (case-insensitive)
- `$` - End of string

#### NEW NIC Pattern: `^[0-9]{12}$`

- `^` - Start of string
- `[0-9]{12}` - Exactly 12 digits
- `$` - End of string

#### Combined Pattern: `^(?:[0-9]{9}[VX]|[0-9]{12})$`

- `^` - Start of string
- `(?:...)` - Non-capturing group
- `[0-9]{9}[VX]` - OLD NIC pattern
- `|` - OR operator (alternation)
- `[0-9]{12}` - NEW NIC pattern
- `$` - End of string

---

## 📊 Information Extraction

### NEW NIC Structure

The NEW NIC format encodes information in its 12 digits:

```
1  9  9  9  2  3  4  5  6  7  8  9
└────┬────┘ └───┬───┘ └─────┬─────┘
   Year    Day Code   Serial Number
```

### Birth Year Extraction

The first 4 digits represent the birth year:

```python
birth_year = int(nic[0:4])
# Example: "199923456789" → 1999
```

### Gender Determination

The next 3 digits (day code) determine gender:

- **Day code 001-366**: Male (represents day of year)
- **Day code 501-866**: Female (represents day of year + 500)

```python
day_code = int(nic[4:7])

if day_code >= 500:
    gender = "Female"
    actual_day = day_code - 500
else:
    gender = "Male"
    actual_day = day_code

# Example 1: "199923456789" → day_code=234 → Male, day 234
# Example 2: "200056789012" → day_code=567 → Female, day 67
```

### Why This Encoding?

This encoding scheme allows:
1. **Easy identification** of birth year
2. **Compact representation** of both birth date and gender
3. **Error detection** (day codes outside valid ranges are invalid)

---

## 🧪 Testing

### Automated Test Suite

The project includes a comprehensive test suite with 30+ test cases:

**Test Categories**:
1. ✅ Valid OLD NIC tests (7 cases)
2. ✅ Valid NEW NIC tests (5 cases)
3. ❌ Invalid suffix tests (3 cases)
4. ❌ Invalid length tests (6 cases)
5. ❌ Invalid character tests (3 cases)
6. 🔄 Edge cases (4 cases)
7. 📊 Information extraction tests (5 cases)
8. 🤖 DFA simulation tests (4 cases)

### Running Tests

```bash
python tests/run_tests.py
```

### Sample Test Output

```
================================================================================
NIC VALIDATOR - AUTOMATED TEST SUITE
================================================================================

================================================================================
TEST CATEGORY 1: Valid OLD NIC (9 digits + V/X)
================================================================================

✓ PASS | Standard OLD NIC with V
     NIC: 931234567V
     Expected: VALID OLD NIC
     Actual:   VALID OLD NIC

✓ PASS | Standard OLD NIC with X
     NIC: 123456789X
     Expected: VALID OLD NIC
     Actual:   VALID OLD NIC

...

================================================================================
TEST RESULTS SUMMARY
================================================================================
TOTAL TESTS:  32
PASSED:       32 ✓
FAILED:       0 ✗
PASS RATE:    100.0%
================================================================================
```

---

## 📸 Screenshots

### Web Interface

*[Screenshot placeholder: Main validation form]*

![Main Interface](screenshots/main_interface.png)

### Validation Result - Valid OLD NIC

*[Screenshot placeholder: Valid OLD NIC result]*

![Valid OLD NIC](screenshots/valid_old_nic.png)

### Validation Result - Valid NEW NIC with Information

*[Screenshot placeholder: Valid NEW NIC with extracted information]*

![Valid NEW NIC](screenshots/valid_new_nic.png)

### DFA Simulation Transitions

*[Screenshot placeholder: DFA transition log]*

![DFA Simulation](screenshots/dfa_simulation.png)

### Invalid NIC Error Message

*[Screenshot placeholder: Invalid NIC error]*

![Invalid NIC](screenshots/invalid_nic.png)

---

## 🎓 Educational Value

This project demonstrates several key concepts from **Automata Theory and Formal Languages**:

### 1. Regular Languages
- NIC formats are **regular languages** (can be recognized by finite automata)
- Regular expressions define these languages concisely

### 2. Finite Automata
- DFA implementation shows practical application of state machines
- Transition functions are clearly defined and implemented
- Demonstrates accept/reject states

### 3. Pattern Matching
- Regular expressions provide efficient pattern matching
- Both compiled and non-compiled regex usage

### 4. Language Recognition
- Shows difference between accepting and generating strings
- Demonstrates language membership testing

### 5. Equivalence of RE and DFA
- Both methods validate the same language
- Proves that regular expressions and DFAs are equivalent in power

---

## 🛠️ Technical Details

### Technologies Used

- **Python 3.7+**: Core programming language
- **Flask**: Web framework for HTTP server and routing
- **Regular Expressions**: Built-in `re` module
- **HTML5/CSS3**: Frontend interface
- **JavaScript (ES6)**: Client-side form handling and API calls

### Design Patterns

- **Strategy Pattern**: Different validation strategies (RE vs DFA)
- **Factory Pattern**: Validator creation based on NIC type
- **MVC Pattern**: Separation of model (validators), view (HTML), and controller (Flask routes)

### Code Quality

- ✅ Comprehensive comments and docstrings
- ✅ Type hints where applicable
- ✅ Modular design with separation of concerns
- ✅ Error handling and input validation
- ✅ RESTful API design

---

## 🔧 Configuration

### Flask Configuration

Edit `app.py` to change server settings:

```python
# Debug mode (set to False in production)
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Styling Customization

Edit `static/styles.css` to customize the appearance:

```css
/* Change primary color */
.header {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

/* Change button color */
.btn-validate {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}
```

---

## 📚 API Documentation

### POST /validate

Validate a NIC number.

**Request**:
```json
{
  "nic": "199923456789"
}
```

**Response** (Success):
```json
{
  "nic": "199923456789",
  "valid": true,
  "validation_result": "VALID NEW NIC",
  "nic_type": "NEW",
  "info": {
    "birth_year": 1999,
    "gender": "Male",
    "day_code": 234,
    "actual_day": 234,
    "valid": true,
    "nic_type": "NEW NIC"
  },
  "dfa_result": {
    "valid": true,
    "type": "VALID NEW NIC",
    "dfa_used": "NEW_NIC_DFA",
    "transitions": [...]
  }
}
```

**Response** (Error):
```json
{
  "nic": "931234567Z",
  "valid": false,
  "validation_result": "INVALID NIC",
  "nic_type": "INVALID",
  "info": {
    "error": "NIC does not match OLD or NEW format",
    "expected_formats": [...]
  }
}
```

### GET /api/info

Get API information and usage instructions.

**Response**:
```json
{
  "name": "NIC Validator API",
  "version": "1.0",
  "description": "Validate Sri Lankan NIC numbers using RE and DFA",
  "endpoints": {...},
  "supported_formats": {...}
}
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Report Bugs**: Open an issue describing the bug
2. **Suggest Features**: Propose new features or improvements
3. **Submit Pull Requests**: Fix bugs or add features
4. **Improve Documentation**: Enhance README or code comments

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit with clear messages: `git commit -m "Add feature X"`
5. Push to your fork: `git push origin feature-name`
6. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 NIC Validator Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👥 Authors

- **Your Name** - *Initial work* - [Your GitHub](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- Sri Lanka Department of Registration of Persons for NIC format specifications
- Automata Theory course materials and professors
- Flask framework documentation
- Python community for excellent libraries and tools

---

## 📞 Support

For questions, issues, or suggestions:

- **Email**: your.email@example.com
- **GitHub Issues**: [Open an issue](https://github.com/yourusername/nic-validator/issues)
- **Documentation**: See this README and code comments

---

## 🔮 Future Enhancements

Potential improvements for future versions:

- [ ] Add validation for other ID formats (Passport, Driving License)
- [ ] Implement batch validation (upload CSV file)
- [ ] Add database storage for validation history
- [ ] Create mobile app version (React Native/Flutter)
- [ ] Add more detailed birth date extraction (not just year)
- [ ] Implement NFA (Non-deterministic Finite Automaton) version
- [ ] Add visualization of DFA state diagram
- [ ] Support for API authentication and rate limiting
- [ ] Multi-language support (Sinhala, Tamil)
- [ ] Add QR code generation for valid NICs

---

## 📝 Version History

- **v1.0** (2025-01-XX)
  - Initial release
  - OLD and NEW NIC validation
  - DFA and RE implementations
  - Flask web interface
  - Comprehensive test suite
  - Full documentation

---

<div align="center">

**Made with ❤️ for Automata Theory Assignment**

*Star ⭐ this repository if you found it helpful!*

</div>
