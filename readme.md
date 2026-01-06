# QA Automation Coding Test
This project contains automated UI test cases written in Python using Pytest and Selenium WebDriver.  
The tests cover login functionality and basic data extraction on the demo website:
https://www.saucedemo.com/

The project follows a Page Object Model structure.

## Test Scenarios Covered
1. Successful login using a valid user
2. Failed login using a locked-out user
3. Login, extract product data from the inventory page, write it to a file, and log out again

## Requirements

Python 3.8 or higher must be installed.

Dependencies used:
- pytest
- pytest-html
- selenium
- webdriver-manager

(All dependencies are listed in "requirements.txt")

## How To Run The Tests
You can run all tests using the provided scripts.

Windows
Run:
> run_tests.bat

This will:
- install dependencies (if needed)
- run the tests
- generate "report.html"

macOS/Linux
Give execute permission to the shell script:

> chmod +x run_tests.sh

Then run:
> ./run_tests.sh

## Test Report
After the run finishes, an HTML report is created:
report.html

## Notes
- WebDriver is managed automatically using "webdriver-manager"
- Pytest fixtures are used to manage browser creation and teardown
- Explicit waits are used in the Page Objects to stabilise interactions

## Author
Automation test submission as part of a coding assessment.
