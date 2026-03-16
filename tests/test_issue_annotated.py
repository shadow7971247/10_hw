from selene import browser, be, by
import allure
from allure_commons.types import Severity


@allure.feature("GitHub")
@allure.story("Просмотр репозитория")
@allure.title("Проверка наличия вкладки Issues")
@allure.tag("web", "github")
@allure.severity(Severity.NORMAL)
@allure.label("owner", "gizatullin")
@allure.link("https://github.com", name="GitHub")
def test_github():
    with allure.step("Открываем главную страницу GitHub"):
        browser.open("https://github.com")

    with allure.step("Ищем репозиторий shadow7971247"):
        browser.element(".header-search-button").click()
        browser.element(".FormControl-input").send_keys(
            "shadow7971247/shadow7971247.github.io"
        )
        browser.element(".FormControl-input").submit()

    with allure.step("Переходим в репозиторий"):
        browser.element(by.link_text("shadow7971247/shadow7971247.github.io")).click()

    with allure.step("Проверяем наличие вкладки Issues"):
        browser.element("#issues-tab").should(be.visible)
