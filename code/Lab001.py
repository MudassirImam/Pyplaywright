def test_login():
        page.goto("https://app.vwo.com/#/login")
        page.get_by_role("textbox", name="Email address").click()
        page.get_by_role("textbox", name="Email address").fill("mudassir")
        page.get_by_role("textbox", name="Password").click()
        page.get_by_role("textbox", name="Password").fill("mudassir")
        page.locator(".checkbox-radio-icon > use").first.click()
        page.get_by_role("button", name="Sign in", exact=True).click()
