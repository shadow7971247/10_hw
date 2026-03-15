from selene import browser, be, by
import allure


@allure.step("Открываем главную страницу GitHub")
def open_main_page():
    browser.open("https://github.com")


@allure.step("Ищем репозиторий {repo}")
def search_for_repository(repo):
    browser.element(".header-search-button").click()
    browser.element(".FormControl-input").send_keys(repo)
    browser.element(".FormControl-input").submit()


@allure.step("Переходим в репозиторий {repo}")
def go_to_repository(repo):
    browser.element(by.link_text(repo)).click()


@allure.step("Проверяем наличие вкладки Issues")
def check_issues_tab():
    browser.element("#issues-tab").should(be.visible)


def test_github():
    open_main_page()
    search_for_repository("shadow7971247/shadow7971247.github.io")
    go_to_repository("shadow7971247/shadow7971247.github.io")
    check_issues_tab()
