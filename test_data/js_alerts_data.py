import pytest

class JSAlertsData:

    URL = "/javascript_alerts"
    HEADER_BEFOR_PART = "The Internet"
    HEADER_AFTER_PART = "powered by Sauce Labs"
    HEADER = f"{HEADER_BEFOR_PART} {HEADER_AFTER_PART}"
    H3_HEADING = "JavaScript Alerts"
    PARAGRAPH = "Here are some examples of different JavaScript alerts which can be troublesome for automation"
    BUTTONS_AMOUNT = 3
    ALERT_BTN_TITLE = "Click for JS Alert"
    CONFIRM_BTN_TITLE = "Click for JS Confirm"
    PROMPT_BTN_TITLE = "Click for JS Prompt"
    H4_HEADING = "Result:"
    INPUT_TEXT_MIXED_CASE = "Hello"
    INPUT_TEXT_ALPHANUMERIC_SPECIAL_CHARS = "Input123$"
    INPUT_TEXT_SPECIAL_CHAR_AT_START = "$And40"
    INITIAL_EMPTY_RESULT_MSG = ""
    ALERT_POPUP_TXT = "I am a JS Alert"
    CONFIRM_POPUP_TXT = "I am a JS Confirm"
    PROMPT_POPUP_TXT = "I am a JS prompt"
    ALERT_RESULT_MSG = "You successfully clicked an alert"
    CONFIRM_OK_RESULT_MSG = "You clicked: Ok"
    CONFIRM_CENCEL_RESULT_MSG = "You clicked: Cancel"
    START_PART_OF_PROMPT_RESULT_MSG = "You entered:"
    PROMPT_CENCEL_RESULT_MSG = "You entered: null"

    PROMPT_INPUT_VALUES = [
        pytest.param("", id="TC53 - Verify JS Prompt input field with Empty input"),
        pytest.param("   ", id="TC54 - Verify JS Prompt input field with Whitespace only"),
        pytest.param("  Hello", id="TC55 - Verify JS Prompt input field with Leading spaces"),
        pytest.param("Hello  ", id="TC56 - Verify JS Prompt input field with Trailing spaces"),
        pytest.param("1234567890", id="TC57 - Verify JS Prompt input field with Numbers"),
        pytest.param("!@#$%^&*()_+", id="TC58 - Verify JS Prompt input field with Special characters"),
        pytest.param("Hello World", id="TC59 - Verify JS Prompt input field with Latin characters"),
        pytest.param("Привіт, всім!", id="TC60 - Verify JS Prompt input field with Cyrillic characters"),
        pytest.param("Test123! Привіт", id="TC61 - Verify JS Prompt input field with Mixed characters"),
        pytest.param("a", id="TC62 - Verify JS Prompt input field with Short input"),
        pytest.param("A" * 1000, id="TC63 - Verify JS Prompt input field with Long input"),
        pytest.param("<script>alert('xss')</script>", id="TC64 - Verify JS Prompt input field with XSS payload")
    ]



