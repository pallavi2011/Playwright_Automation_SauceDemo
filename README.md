# Playwright Automation for SauceDemo

This project contains automated end-to-end tests for the SauceDemo web application using Playwright and pytest.

## Project Structure

- `pages/`: Page Object Model (POM) classes for SauceDemo pages
- `tests/`: Test cases for end-to-end workflows
- `pytest.ini`: Pytest configuration file

## Getting Started

### Prerequisites
- Python 3.8+
- [pip](https://pip.pypa.io/en/stable/)
- [Playwright](https://playwright.dev/python/)
- [pytest](https://docs.pytest.org/en/stable/)

### Setup
1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install pytest playwright
   playwright install
   ```

### Running Tests
Run all tests with:
```powershell
pytest
```

## Notes
- Test scripts are located in the `tests/` directory.
- Page objects are in the `pages/` directory.

## Improvements 
-Continuous Integration (CI/CD) Pipeline: Integrate the tests into GitHub Actions or Jenkins. This would trigger the full test suite automatically every time a developer pushes new code, ensuring no regressions are introduced.

-Data-Driven Testing: Instead of hard-coding "standard_user," I would use a JSON or CSV file to run the same test with 50 different user profiles.

-Advanced Reporting: Tools like Allure Reports or Playwright Trace Viewer provide a step-by-step timeline, network logs, and console errors, making debugging easier and faster.

## Author
- Pallavi Kuligod
