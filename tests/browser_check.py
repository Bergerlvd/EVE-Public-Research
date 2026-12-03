from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / "docs" / "index.html").as_uri()
with sync_playwright() as p:
    for engine in (p.chromium, p.firefox, p.webkit):
        browser = engine.launch()
        for width, height in ((1440,900),(390,844),(320,640)):
            page = browser.new_page(viewport={"width":width,"height":height})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(url)
            assert page.locator("#status").inner_text() == "Insufficient evidence"
            assert page.locator("#support").inner_text() == "1"
            for preset, expected in (("agree","Corroborated support"),("conflict","Contested"),("unknown","Review required")):
                page.select_option("#preset",preset)
                assert page.locator("#status").inner_text() == expected
            for value, expected in (("A,false\nB,false","Corroborated opposition"),("A,true\n a ,false","Contested"),("","Insufficient evidence"),("A,true\nB,true\n,false","Review required")):
                page.fill("#records",value)
                page.click("#run")
                assert page.locator("#status").inner_text() == expected
            for value, expected in (("A,true\n\nB,maybe","line 3"),("É,true","ASCII"),("<img src=x onerror=alert(1)>,true","ASCII")):
                page.fill("#records",value)
                page.click("#run")
                assert expected in page.locator("#error").inner_text()
                assert page.locator("#status").inner_text() == "—"
            page.click("#reset")
            assert page.locator("#error").inner_text() == ""
            assert page.locator("#status").inner_text() == "Review required"
            page.fill("#records","A,true\nB,true")
            page.locator("#run").focus()
            page.keyboard.press("Enter")
            assert page.locator("#status").inner_text() == "Corroborated support"
            for anchor in ("open-problem-lab","services","partnerships","fr"):
                assert page.locator("#"+anchor).count() == 1
                assert page.locator('a[href="#'+anchor+'"]').count() >= 1
            page.locator('header a[href="#services"]').click()
            assert page.url.endswith("#services")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors, errors
            print(f"PASS {engine.name} {width}x{height}",flush=True)
            page.close()
        browser.close()
