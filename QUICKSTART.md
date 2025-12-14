# Quick Start Guide - NIC Validator

This guide will help you get the NIC Validator up and running quickly.

## Prerequisites

- Python 3.7 or higher installed on your system
- Basic command line knowledge

## Installation Steps

### Step 1: Open Terminal/Command Prompt

Navigate to the project directory:

```bash
cd "c:\Users\chamo\Desktop\Automata\NIC-Validator"
```

### Step 2: Install Flask

```bash
pip install flask
```

Or install from requirements file:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

You should see output like:

```
================================================================================
NIC Validator - Flask Web Application
================================================================================

Starting server...
Access the application at: http://localhost:5000
API documentation at: http://localhost:5000/api/info

Press Ctrl+C to stop the server
================================================================================
```

### Step 4: Open Your Browser

Navigate to:

```
http://localhost:5000
```

### Step 5: Test the Validator

Try these sample NICs:

**Valid OLD NIC**:
- `931234567V`
- `123456789X`

**Valid NEW NIC**:
- `199923456789`
- `200056789012`

**Invalid NIC**:
- `931234567Z` (wrong suffix)
- `1993A2345678` (contains letter)

## Running Tests

To run the automated test suite:

```bash
python tests/run_tests.py
```

## Testing Individual Modules

### Test Regular Expression Validator

```bash
python nic_validator.py
```

### Test DFA Validator

```bash
python dfa_validator.py
```

## Troubleshooting

### Issue: "Flask is not installed"

**Solution**:
```bash
pip install flask
```

### Issue: "Port 5000 is already in use"

**Solution**: Edit `app.py` and change the port:

```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### Issue: "Module not found"

**Solution**: Make sure you're in the correct directory:

```bash
cd "c:\Users\chamo\Desktop\Automata\NIC-Validator"
```

## Next Steps

1. Read the full README.md for detailed documentation
2. Explore the code with comments explaining each function
3. Try modifying the CSS in `static/styles.css` to customize the interface
4. Add your own test cases in `tests/test_inputs.txt`

## Quick Reference

### File Structure

```
NIC-Validator/
├── app.py                 # Main Flask application
├── nic_validator.py       # RE-based validator
├── dfa_validator.py       # DFA-based validator
├── templates/
│   └── index.html         # Web interface
├── static/
│   └── styles.css         # Styling
└── tests/
    ├── test_inputs.txt    # Test data
    └── run_tests.py       # Test runner
```

### Common Commands

Start server: `python app.py`
Run tests: `python tests/run_tests.py`
Test RE module: `python nic_validator.py`
Test DFA module: `python dfa_validator.py`

---

**Need help?** Check the main README.md file for detailed documentation.
