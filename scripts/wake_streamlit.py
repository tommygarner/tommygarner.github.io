"""Open each Streamlit demo and press the wake button if the app is asleep."""
from playwright.sync_api import sync_playwright

APPS = [
    "https://thesetlist.streamlit.app/",
    "https://event-explorer.streamlit.app/",
    "https://wedgie-tracker-dashboard.streamlit.app/",
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    for url in APPS:
        page.goto(url, timeout=90_000)
        page.wait_for_timeout(8_000)
        button = page.get_by_role("button", name="Yes, get this app back up!")
        if button.count():
            button.click()
            page.wait_for_timeout(60_000)
            print("woke", url)
        else:
            print("awake", url)
    browser.close()
