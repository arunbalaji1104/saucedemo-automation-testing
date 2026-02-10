# Automated Testing of E-commerce Web Application

## Application Under Test
https://www.saucedemo.com/

## Project Overview
This project automates the functional testing of a demo e-commerce web application using Selenium WebDriver and Pytest.  
It validates core user flows such as login, product selection, cart operations, sorting functionality, and checkout-related actions.

## Tech Stack
- Python
- Selenium WebDriver
- Pytest
- Pytest-HTML
- WebDriver Manager

## Project Structure
saucedemo_automation/
├── pages/
│   ├── login_page.py
│   └── products_page.py
├── tests/
│   ├── test_login.py
│   ├── test_cart_flow.py
│   └── test_sorting.py
├── config/
├── conftest.py
├── requirements.txt
└── README.md

## Test Scenarios Covered
- Login with valid credentials
- Add random products to cart
- Validate cart item count
- Verify product sorting (Price: Low to High)
- HTML report generation

## How to Run the Tests
1. Install dependencies:
   pip install -r requirements.txt

2. Execute tests with report:
   pytest --html=report.html

## Test Report
After execution, an HTML report (`report.html`) is generated with detailed test results.

## Key Highlights
- Page Object Model implemented for maintainability
- Pytest fixtures used for browser setup and teardown
- Random product selection to simulate real user behavior
- Assertions used for validation
- Clean and modular framework design