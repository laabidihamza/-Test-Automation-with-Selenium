# Automation Exercise Test Suite

This project contains automated tests for the [Automation Exercise](https://automationexercise.com/) demo e-commerce website using Selenium WebDriver and pytest.

## Project Structure

```
├── conftest.py              # pytest configuration and fixtures
├── README.md               # Project documentation
└── tests/                  # Test files
    ├── test_add_to_cart.py # Tests for adding products to cart
    ├── test_checkout.py    # Tests for checkout process
    ├── test_navigation.py  # Tests for website navigation
    └── test_search.py      # Tests for product search functionality
```

## Prerequisites

- Python 3.7+
- Google Chrome browser
- Internet connection (tests run against live website)

## Installation

1. Clone or download this repository
2. Install required packages:

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install the dependencies manually:

```bash
pip install pytest selenium webdriver-manager
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest tests/test_add_to_cart.py
```

### Run with verbose output
```bash
pytest -v
```

### Run tests in parallel (if pytest-xdist is installed)
```bash
pytest -n 2
```

## Test Configuration

The tests use Chrome WebDriver managed automatically by `webdriver-manager`. Each test function receives a fresh browser instance through the `driver` fixture defined in `conftest.py`.

## Test Coverage

- **Add to Cart**: Verifies products can be added to the shopping cart
- **Checkout**: Tests the complete checkout process including login and payment
- **Navigation**: Ensures proper navigation between website pages
- **Search**: Validates product search functionality

## Notes

- Tests run against the live Automation Exercise website
- Some tests may require valid login credentials (update in test files as needed)
- Tests include waits and assertions to ensure reliable execution
- Browser windows are automatically maximized and closed after each test

## Contributing

When adding new tests:
1. Follow the existing naming convention (`test_*.py`)
2. Use the `driver` fixture for browser automation
3. Include appropriate waits using `WebDriverWait`
4. Add descriptive assertions to validate expected behavior

## Dependencies

- pytest: Testing framework
- selenium: Browser automation
- webdriver-manager: Automatic WebDriver management