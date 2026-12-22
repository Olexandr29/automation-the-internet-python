[![Run tests on Linux](https://github.com/Olexandr29/automation-the-internet-python/actions/workflows/first_flow.yml/badge.svg)](https://github.com/Olexandr29/automation-the-internet-python/actions/workflows/first_flow.yml)

# Python UI Test Automation Framework for the Internet
The goal of the repository and the project in general is to strengthen Python programming skills and gain practical experience out of tutorial-based learning but also with realistic web applications(app) with standard web elements that are commonly used across most web apps and across different business domains.

The application under test (AUT) is: https://the-internet.herokuapp.com/.

Additionally this project provides an opportynity to:
- Apply practical experience with Selenium WebDriver, GitHub Actions and Allure reporting that was gained in previous [Java](https://github.com/Olexandr29/eCommerce) and [JavaScript](https://github.com/Olexandr29/eCommerce_JS) projects.
- Broadedn automation quality assurance (AQA) experience out of the eCommerce domain.
- Expand my AQA tech stack and broaden the range of projects I am qualified to work on.
## Tech Stack
- Python
- Selenium WebDriver
- Pytest
- Docker
- GitHub Actions
- Allure report
## Project Structure
```text
automation-the-internet-python/
├── .github/
│   └── workflows/
│       └── first_flow.yml
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── secure_page.py
├── test_data/
│   └── login_data.py
├── tests/
│   ├── base_test.py
│   └── test_login.py
├── .gitignore
└── README.md
```
## Run Tests
<details><summary> <b> Pytest Configuration</b> </summary>
The project execution settings are defined in the `pytest.ini` file.

The following parameters are configured:

- `reruns = 2` – automatically reruns failed tests up to 2 times.
- `base_url` – defines the base URL of the application under test.
- `markers` – registers available test markers (`smoke`, `regression`).

These settings can be modified in `pytest.ini` to adjust test execution behavior.
</details>

<details><summary> <b> 1) Remotely </b> </summary>

Tests run via GitHub Actions. [The workflow](https://github.com/Olexandr29/automation-the-internet-python/actions/workflows/first_flow.yml) is triggered automatically on:
- push
- pull request
- a schedule basis(on the first day of each month)
- and also can be triggered manually.

Full details you can overview via Allure report that is implemented in the workflow.
The Allure report deployed on home page and available by [link](https://olexandr29.github.io/automation-the-internet-python/#)

Additionally, the raw results are uploaded as a GitHub Actions artifact and can be downloaded from the corresponding workflow run.
The report can be further generated locally via the following command:
```
allure serve allure-results
```

</details>

<details><summary> <b>2) Locally</b> </summary>
<details><summary>A) For running all tests</summary>

-  Use the following command:
```
pytest
```
The project configuration includes automatic reruns for failed tests. Each failed test can be rerun up to 2 times.
The result of the test run will contain the information just about testing session and without print messages.

- To run all tests with info about testing session and print messages use the `-s` option. 
The command is next:
```py
pytest -s
```

- For running test with Allure use:
```
pytest --alluredir=allure-results
```
- For generating and opening Allure report use:
```
allure generate allure-results -o allure-report --clean
allure open allure-report
```
- Run automated PowerShell script to
execute automated tests with Allure
report generating by one command:
```
./utils/run_tests_with_history.ps1
```
The script automatically performs the following operations:
- Cleans previous Allure test results and creates a new results directory.
- Adds environment information to the Allure results.
- Creates executor information identifying the run as a local test execution.
- Restores test execution history from the previous Allure report, if available.
- Executes Pytest with the supplied arguments.
- Generates a new Allure report, preserving the restored execution history.
- Automatically opens the generated report in a browser.
</details>

<details><summary> B) For running one or several tests</summary>

- run specific test use next command:
```
pytest -k "specific test name"
```
- run several tests:
```
pytest -k "specific-test-name1 or specific-test-name2"
```
- run specific test class(test suite):
```
pytest -k "specific test class name"
```
- run several test suites:
```
pytest -k "specific-test-class-name1 or specific-test-class-name2"
```
- run test by markers:
```
pytest -m smoke
```
or
```
pytest -m regression
```
For this purpose specific test were marked (e.g. ` @pytest.mark.smoke`) and added to the `pytest.ini` file 

For the commands mentioned here (for running the specific tests) can be added flags and/or Allure directory to see more complex info.


- run specific tests with Allure report by passing additional Pytest arguments for PowerShell script:

- run smoke tests with Allure report:
```
./utils/run_tests_with_history.ps1 -m smoke
```
- run several tests with Allure report:
```
./utils/run_tests_with_history.ps1 -k "specific-test-name1 or specific-test-name2"
```
- run several test suites with Allure report:
```
./utils/run_tests_with_history.ps1 -k "specific-test-class-name1 or specific-test-class-name2"
```
Additional information:

The script must be executed from the project root directory.

The -s Pytest option is enabled by default to display print statements during test execution.

Additional Pytest arguments can be passed directly to the script.

On the first execution, no previous Allure history is available. History is restored automatically on subsequent runs, provided the previous report exists.

Previous test results are cleared before each execution, while the Allure history is preserved separately.

The generated results are stored in allure-results/, and the HTML report is stored in allure-report/.
</details>


</details>

