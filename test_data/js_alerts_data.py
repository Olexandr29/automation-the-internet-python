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
        "",
        "   ",
        "  Hello",
        "Hello  ",
        "1234567890",
        "!@#$%^&*()_+",
        "Hello World",
        "Привіт, всім!",
        "Test123! Привіт",
        "a",
        "A" * 1000,
        "<script>alert('xss')</script>",
    ]



