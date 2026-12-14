"""Exercise the rendered DoukiMD website on a loopback preview."""

import argparse

from urllib.parse import urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright


def with_portuguese(route):
    """Add a Portuguese record to the real index for accent folding."""
    response = route.fetch()
    records = response.json()
    records.append(
        {
            "schema_version": 1,
            "title": "Ciência aberta",
            "text": "Divulgação de pesquisas",
            "url": "about/",
        }
    )
    route.fulfill(response=response, json=records)


def check_section_navigation(page, base: str, mobile: bool) -> None:
    """Verify that each section menu selects only the current page."""
    for path, title in (
        ("projects/alliance/coordinator/", "Alliance Coordinator"),
        ("projects/list/", "Alliance Projects"),
        ("programs/guides/contribution/", "Contribution Guidelines"),
        ("programs/guides/coding-tips/", "Coding Tips"),
        ("programs/external/gsoc/", "GSoC Overview"),
        ("programs/external/gsoc/guides/mentors/", "Mentors Guide"),
        ("programs/external/gsoc/templates/project-ideas/", "Project Idea"),
    ):
        page.goto(urljoin(base, path))
        if mobile:
            page.locator(".osl-mobile-section-nav__summary").click()
        section = page.locator(
            ".osl-mobile-section-nav" if mobile else ".osl-side-nav"
        )
        current = section.locator('a[aria-current="page"]')
        expect(current).to_be_visible()
        expect(current).to_have_text(title)
        expect(section.locator("a.active")).to_have_count(1)
        for guide in ("Contribution Guidelines", "Coding Tips"):
            expect(section.get_by_text(guide, exact=True)).to_have_count(1)
        if path.startswith("programs/external/gsoc/"):
            expect(section.get_by_text("Guides Overview")).to_have_count(0)
            groups = section.locator(
                ".osl-mobile-section-nav__group-summary"
                if mobile
                else ".osl-side-nav__group-title"
            )
            expect(groups).to_have_text(
                ["Guides", "Templates", "Contributor Guides"]
            )
            for label in ("Overview", "External Programs", "OSL Alliance"):
                expect(section.get_by_text(label, exact=True)).to_have_count(0)
        else:
            expect(
                section.get_by_text("OSL Alliance", exact=True)
            ).to_have_count(1)
    old_guide = "programs/external/gsoc/guides/contributor/"
    for legacy in ("programs/", "programs/external/", old_guide):
        page.goto(urljoin(base, legacy))
        expect(page).to_have_url(urljoin(base, "programs/external/gsoc/"))
    page.goto(urljoin(base, old_guide + "#review-process"))
    expect(page.locator("#review-process")).to_be_visible()


def check_site(browser, base: str, mobile: bool) -> None:
    """Use navigation, local index, blog controls and article pages."""
    width = 390 if mobile else 1440
    page = browser.new_page(viewport={"width": width, "height": 900})
    page.route("https://**/*", lambda route: route.abort())
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(base)
    expect(page.locator("footer").first).to_be_visible()
    if mobile:
        page.locator(".navbar-toggler").click()
        menu = page.locator("#offcanvasNav.show")
        menu.get_by_role("button", name="Programs").click()
        menu = menu.locator(".accordion-collapse.show")
    else:
        page.locator(".navbar .dropdown-toggle").first.click()
        menu = page.locator(".dropdown-menu.show").first
    expect(menu.locator('a[href="programs/external/gsoc/"]')).to_be_visible()
    expect(menu.locator("a")).to_have_count(1)
    search = page.locator("#osl-search-mobile" if mobile else "#osl-search")
    results = page.locator(".osl-search-item:visible")
    search.fill("visualización de datos")
    expect(results.first).to_be_visible()
    search.press("Escape")
    expect(results.first).to_be_hidden()
    search.fill("gift david")
    expect(results.first).to_have_attribute(
        "href", urljoin(base, "about/team/")
    )
    search.press("ArrowDown")
    search.press("Enter")
    expect(page.locator(".team-card").first).to_be_visible()
    check_section_navigation(page, base, mobile)
    for path, card in (
        ("partnership/partners/", ".partner-card"),
        ("projects/list/", ".project-card"),
        ("blog/", ".post-card"),
    ):
        page.goto(urljoin(base, path))
        expect(page.locator(card).first).to_be_visible()
        if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
            raise AssertionError(f"{path} overflows at {width}px")
    page.locator(".page-number").nth(1).click()
    expect(page.locator(".post-card").first).to_be_hidden()
    page.locator(".post-card:visible .post_tag").first.click()
    expect(page.locator("#clear-tag")).to_be_visible()
    page.locator(".post-card:visible .post_link a").first.click()
    expect(page.locator("main h1").first).to_be_visible()

    page.route("**/search.json", with_portuguese)
    if mobile:
        page.locator(".navbar-toggler").click()
    search.fill("divulgacao de pesquisas")
    expect(results.first).to_have_attribute("href", urljoin(base, "about/"))
    if errors:
        raise AssertionError(errors)
    page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", default="http://127.0.0.1:8000/")
    args = parser.parse_args()
    if urlsplit(args.url).hostname not in {"localhost", "127.0.0.1"}:
        parser.error("Use a local preview")
    with sync_playwright() as engine:
        browser = engine.chromium.launch()
        for mobile in (False, True):
            check_site(browser, args.url, mobile)
        browser.close()
