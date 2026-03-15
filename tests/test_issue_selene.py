from selene import browser, be, have, by


def test_github():
    browser.open("https://github.com")

    browser.element(".header-search-button").click()
    browser.element(".FormControl-input").send_keys(
        "shadow7971247/shadow7971247.github.io"
    )
    browser.element(".FormControl-input").submit()
    browser.element(by.link_text("shadow7971247/shadow7971247.github.io")).click()
    browser.element("#issues-tab").should(be.visible)
