import re
from playwright.sync_api import Page, expect

# e

def test_has_title(page: Page):
    page.goto("https://playwright.dev/") # 페이지 이동

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Playwright")) # 타이틀 체크

def test_get_started_link(page: Page):
    page.goto("https://playwright.dev/")

    # Click the get started link.
    page.get_by_role("link", name="Get started").click() # Get started 버튼 클릭
    # 중복된 요소가 발생하지 않게 명확하게 지정해주는 것이 중요함
    page.get_by_role("link", name="Writing tests", exact=True).click()
    page.get_by_role("link", name="Writing tests", exact=True).click()
    # page.locator('a[href="/python/docs/writing-tests"]').click()

    # Expects page to have a heading with the name of Installation.
    expect(page.get_by_role("heading", name="Writing tests")).to_be_visible() # 헤딩에 있는 설치 요소 visible
