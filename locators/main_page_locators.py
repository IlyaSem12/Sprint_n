from selenium.webdriver.common.by import By
from config import FROM_INPUT_DATA, TO_INPUT_DATA


class MainPageLocators:
    """Все локаторы главной страницы, разбитые по блокам"""
    class YaMapsLocators:
        POINT_A = ( By.XPATH, f"//ymaps[contains(@class,'route-pin')]//ymaps[contains(text(), '{FROM_INPUT_DATA}')]" )
        POINT_B = ( By.XPATH, f"//ymaps[contains(@class,'route-pin')]//ymaps[contains(normalize-space(), '{TO_INPUT_DATA}')]" )
    
    class DstInputs:
        FROM_INPUT = (By.ID, "from")
        TO_INPUT = (By.ID, "to")

    class TransportPickerLocators:
        TYPE_PICKER = (By.CSS_SELECTOR, ".type-picker.shown")
        ACTIVE_MODE = (By.CSS_SELECTOR, ".modes-container .mode.active")
        RESULT_TEXT = (By.CSS_SELECTOR, ".results-text .text")
        RESULT_DURATION = (By.CSS_SELECTOR, ".results-text .duration")
        CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(@class,'button') and text()='Вызвать такси']" )
        BOOK_BUTTON = ( By.XPATH, "//button[contains(@class,'button') and text()='Забронировать']" )
        CAR_TYPE = (By.XPATH, "//div[contains(@class,'types-container')]/div[contains(@class,'type')][.//img[contains(@src,'car')]]")
        WALK_TYPE = (By.XPATH, "//div[contains(@class,'types-container')]/div[contains(@class,'type')][.//img[contains(@src,'walk')]]")
        TAXI_TYPE = (By.XPATH, "//div[contains(@class,'types-container')]/div[contains(@class,'type')][.//img[contains(@src,'taxi')]]")
        BIKE_TYPE = (By.XPATH, "//div[contains(@class,'types-container')]/div[contains(@class,'type')][.//img[contains(@src,'bike')]]")
        SCOOTER_TYPE = (By.XPATH, "//div[contains(@class,'types-container')]/div[contains(@class,'type')][.//img[contains(@src,'scooter')]]")
        DRIVE_TYPE = (By.CSS_SELECTOR, ".types-container .type.drive")
        ACTIVE_TYPE = (By.CSS_SELECTOR, ".types-container .type.active")
        DISABLED_TYPES = (By.CSS_SELECTOR, ".types-container .type.disabled")
        OPTIMAL_MODE = (By.CSS_SELECTOR, ".modes-container .mode:nth-child(1)")
        FAST_MODE    = (By.CSS_SELECTOR, ".modes-container .mode:nth-child(2)")
        CUSTOM_MODE  = (By.CSS_SELECTOR, ".modes-container .mode:nth-child(3)")
    
    class TariffPickerLocators:
        FORM = (By.CSS_SELECTOR, ".tariff-cards")
        TARIFF_CARDS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
        ACTIVE_TARIFF = (By.CSS_SELECTOR, ".tariff-cards .tcard.active")
        WORK_TARIFF      = (By.XPATH, "(//div[contains(@class,'tcard')])[1]")
        SLEEPY_TARIFF    = (By.XPATH, "(//div[contains(@class,'tcard')])[2]")
        VACATION_TARIFF  = (By.XPATH, "(//div[contains(@class,'tcard')])[3]")
        TALKATIVE_TARIFF = (By.XPATH, "(//div[contains(@class,'tcard')])[4]")
        COMFORT_TARIFF   = (By.XPATH, "(//div[contains(@class,'tcard')])[5]")
        GLOSSY_TARIFF    = (By.XPATH, "(//div[contains(@class,'tcard')])[6]")
        PHONE_FIELD = (By.CSS_SELECTOR, ".np-button")
        PAYMENT_FIELD = (By.CSS_SELECTOR, ".pp-button")
        COMMENT_INPUT = (By.ID, "comment")
        REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, ".reqs")
        ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")
        TARIFF_INFO_BUTTON_BY_NAME = (
            By.XPATH,
            "//div[contains(@class,'tcard')][.//div[contains(@class,'tcard-title') and text()='{}']]//button[contains(@class,'tcard-i')]"
        )
        TARIFF_TOOLTIP_BY_NAME = (
            By.XPATH,
            "//div[contains(@class,'tcard')][.//div[contains(@class,'tcard-title') and text()='{}']]"
            "//div[contains(@class,'i-floating')]"
        )
        TARIFF_TOOLTIP_DESCRIPTION_BY_NAME = (
            By.XPATH,
            "//div[contains(@class,'tcard')][.//div[contains(@class,'tcard-title') and text()='{}']]"
            "//div[contains(@class,'i-dPrefix')]"
        )
        TARIFF_BY_NAME = (
            By.XPATH,
            "//div[contains(@class,'tcard')][.//div[contains(@class,'tcard-title') and text()='{}']]"
        )
        WORK_TARIFF_PRICE = ( By.CSS_SELECTOR, ".tariff-cards .tcard:nth-child(1) .tcard-price" )
        REQS_HEADER = (By.CSS_SELECTOR, ".reqs-header")
        REQS_BODY = (By.CSS_SELECTOR, ".reqs-body")
        LAPTOP_TABLE_CHECKBOX = ( By.CSS_SELECTOR, ".r-type-switch input.switch-input")
        LAPTOP_TABLE_SWITCH = ( By.CSS_SELECTOR, ".r-type-switch .slider.round" )
            
    class TaxiOrderStatusLocators:
        ORDER_HEADER = (By.CSS_SELECTOR, ".order-header")
        ORDER_TITLE = (By.CSS_SELECTOR, ".order-header-title")
        ORDER_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
        SEARCH_TITLE = (By.XPATH, "//div[contains(@class,'order-header-title') and contains(text(),'Поиск машины')]")
        DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
        DRIVER_NAME = (
            By.XPATH,
            "//div[contains(@class,'order-btn-group')][.//div[contains(@class,'order-btn-rating')]]/div[last()]"
        )
        ORDER_BUTTONS = (By.CSS_SELECTOR, ".order-btn-group")
        CANCEL_BUTTON = ( By.CSS_SELECTOR, ".order-btn-group:nth-child(2) button" )
        DETAILS_BUTTON = ( By.XPATH, "//div[contains(@class,'order-buttons')]//button[.//img[@alt='burger']]" )
        ORDER_DETAILS = (By.CSS_SELECTOR, ".order-details")
        DETAIL_ROWS = (By.CSS_SELECTOR, ".order-details-row")
        FROM_ADDRESS = ( By.CSS_SELECTOR, ".order-details-row:nth-child(1) .o-d-h" )
        TO_ADDRESS = ( By.CSS_SELECTOR, ".order-details-row:nth-child(2) .o-d-h" )
        TRIP_INFO_TITLE = (By.CSS_SELECTOR, ".order-details-row:nth-child(4) .o-d-h")
        TRIP_PRICE = (By.CSS_SELECTOR, ".order-details-row:nth-child(4) .o-d-sh")
        PAYMENT_METHOD = ( By.CSS_SELECTOR, ".order-details-row:nth-child(3) .o-d-h" )
        CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
        CAR_TARIFF_IMAGE = (By.CSS_SELECTOR, ".order-number img")
        DRIVER_PHOTO = (By.CSS_SELECTOR, ".order-btn-group:nth-child(1) img")
        DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
        DRIVER_NAME = (By.CSS_SELECTOR, ".order-btn-group:nth-child(1) > div:last-child")
        TIMER = (By.CSS_SELECTOR, ".order-header-title")