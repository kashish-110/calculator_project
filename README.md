# Calculator Project Package

A modular and extensible Python calculator package using object-oriented programming and enums. This package supports basic arithmetic operations like addition, subtraction, multiplication, and division, and can be configured using an external `.ini` file.

## Features

- Object-Oriented Design (`CalculatorProjectPackage` class)
- Enum-based operation handling
- Division by zero error handling
- Configuration file support (`config.ini`)
- Easy to install and use
- Clean code structure and ready for extension


## Installation
    cd calculator_project_package
    pip install .


## Project Structure
calculator_project_package/
│
├── calculator_project_package/
│   ├── __init__.py
│   ├── CalculatorProjectPackage.py
│   ├── CommonEnums.py
│   └── data/
│       └── config.in
│
├── setup.py
├── MANIFEST.in
└── README.md


## Future Enhancements
 
 Add command-line interface (CLI)
 Support for advanced math operations
 Unit tests using pytest
 Publish to PyPI



