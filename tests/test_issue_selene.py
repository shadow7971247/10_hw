from selene import browser, be, have, by


def test_github():
    browser.open("https://github.com")

    browser.element(".header-search-button").click()
    browser.element(".FormControl-input").send_keys("eroshenkoam/allure-example")
    browser.element(".FormControl-input").submit()
    browser.element(by.link_text("eroshenkoam/allure-example")).click()
    browser.element("#issues-tab").should(be.visible)