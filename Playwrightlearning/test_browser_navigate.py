from email.iterators import body_line_iterator

import pytest
from playwright.sync_api import  expect

@pytest.mark.skip
def test_browser_navigation(page)->None:

    title = page.title()
    print(title)
    assert "Way2Automation" in title
    page.wait_for_timeout(3000)
    page.goto("https://gmail.com")
    page.wait_for_timeout(3000)
    page.go_back()   # Go back to previous page
    page.wait_for_timeout(3000)
    page.go_forward()
    page.wait_for_timeout(3000)
    page.reload()

@pytest.mark.skip
def test_shadow_root(page)->None:
    page.goto("chrome://downloads/")
    page.locator("#searchInput").fill("test")

@pytest.mark.skip
def test_mouse_hover(page)->None:
    page.goto("https://way2Automation.com")
    page.locator("ul[id='ast-hf-menu-1']>li>a span:nth-child(2)").nth(1).click()

@pytest.mark.skip
def test_handling_slider(page)->None:
    page.goto("https://jqueryui.com/slider/")
    slider =  page.locator('//div[@id="sliderContainer"] span>input')
    page.wait_for_timeout(3000)
    boundary_box = slider.bounding_box()
    start_x  = boundary_box["x"] + boundary_box["width"]/2
    start_y =  boundary_box["y"] + boundary_box["height"]/2
    page.mouse.move(start_x,start_y)
    page.mouse.down()
    page.mouse.move(start_x + 400, start_y)
    page.mouse.up()


@pytest.mark.skip
def test_resizable(page)->None:
    page.goto("https://www.flipkart.com/audio-video/headset/pr?sid=0pm%2Cfcn&p%5B%5D=facets.connectivity%255B%255D%3DBluetooth&sort=popularity&p%5B%5D=facets.rating%255B%255D%3D3%25E2%2598%2585%2B%2526%2Babove&p%5B%5D=facets.rating%255B%255D%3D4%25E2%2598%2585%2B%2526%2Babove&p%5B%5D=facets.price_range.from%3D599&p%5B%5D=facets.price_range.to%3DMax&p%5B%5D=facets.headphone_type%255B%255D%3DTrue%2BWireless&param=86&hpid=WqCPtE2MbDEYEbYbttXC1qp7_Hsxr70nj65vMAAFKlc%3D&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InZhbHVlQ2FsbG91dCI6eyJtdWx0aVZhbHVlZEF0dHJpYnV0ZSI6eyJrZXkiOiJ2YWx1ZUNhbGxvdXQiLCJpbmZlcmVuY2VUeXBlIjoiVkFMVUVfQ0FMTE9VVCIsInZhbHVlcyI6WyJHcmFiIE5vdyJdLCJ2YWx1ZVR5cGUiOiJNVUxUSV9WQUxVRUQifX0sImhlcm9QaWQiOnsic2luZ2xlVmFsdWVBdHRyaWJ1dGUiOnsia2V5IjoiaGVyb1BpZCIsImluZmVyZW5jZVR5cGUiOiJQSUQiLCJ2YWx1ZSI6IkFDQ0dRUTNDWlpaU0haSloiLCJ2YWx1ZVR5cGUiOiJTSU5HTEVfVkFMVUVEIn19LCJ0aXRsZSI6eyJtdWx0aVZhbHVlZEF0dHJpYnV0ZSI6eyJrZXkiOiJ0aXRsZSIsImluZmVyZW5jZVR5cGUiOiJUSVRMRSIsInZhbHVlcyI6WyJCZXN0IFRydWV3aXJlbGVzcyBIZWFkcGhvbmVzIl0sInZhbHVlVHlwZSI6Ik1VTFRJX1ZBTFVFRCJ9fX19fQ%3D%3D")

    slider = page.locator("//div[@class='iToJ4v Kaqq1s']//div[@class='PYKUdo']")
    page.wait_for_timeout(3000)
    boundary_box = slider.bounding_box()
    start_x = boundary_box["x"] + boundary_box["width"] / 2
    start_y = boundary_box["y"] + boundary_box["height"] / 2
    page.mouse.move(start_x, start_y)
    page.mouse.down()
    page.mouse.move(start_x + 40, start_y =400)
    page.mouse.up()
    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_drag_drop_way1(page)->None:
    page.goto("https://jqueryui.com/droppable/")
    page_iframe = page.locator("//*[@id='content']/iframe")
    item_drag_to = page_iframe.locator("#draggable")
    item_drop_to =  page.locator("#droppable")
    item_drag_to.drag_to(item_drop_to)
    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_drag_drop_way2(page)->None:
    page.goto("https://jqueryui.com/droppable/")
    page_iframe = page.locator("//*[@id='content']/iframe")
    item_drag_to = page_iframe.locator("#draggable")
    item_drop_to = page.locator("#droppable")
    item_drag_to.hover()
    page.mouse.down()
    item_drop_to.hover()
    page.mouse.up()
    page.wait_for_timeout(5000)

@pytest.mark.skip
def test_drag_drop_way3(page)->None:
    page.goto("https://jqueryui.com/droppable/")


@pytest.mark.skip
def test_right_click(page)->None:
    page.goto("https://demoqa.com/automation-practice-form")
    page.locator("#firstName").click(button="right")
    page.wait_for_timeout(5000)


@pytest.mark.skip
def test_alert_accept(page)->None:
    def dialog_handler(dialog):
        page.wait_for_timeout(3000)
        print(dialog.message)
        dialog.accept()

    page.on("dialog",dialog_handler)
    page.goto("https://mail.rediff.com/cgi-bin/login.cgi")
    page.locator("[type='submit']").click()


# Handling accept alert
@pytest.mark.skip
def test_handling_alert2(page)->None:
    page.on("dialog",lambda dialog:(
        print(f"Dialog message : {dialog.message}"),
        dialog.accept()
    ))

    page.goto("https://mail.rediff.com/cgi-bin/login.cgi")
    page.locator("[type='submit']").click()

@pytest.mark.skip
def test_alert_accept(page)->None:
    def dialog_handler(dialog):
        page.wait_for_timeout(3000)
        print(dialog.message)
        dialog.accept()

    page.on("dialog", dialog_handler)
    page.goto("https://demoqa.com/alerts")
    page.locator("#alertButton").click()

@pytest.mark.skip
def test_alert_confirm(page)->None:

    def dialog_handler(dialog):
        page.wait_for_timeout(3000)
        print(f"Dialog Message :{dialog.message}")
        dialog.accept()

    page.on("dialog",dialog_handler)
    page.goto("https://demoqa.com/alerts")
    page.locator("#confirmButton").click()


@pytest.mark.skip
def test_alert_dismiss(page)->None:

    def handle_dialog(dialog):
        page.wait_for_timeout(3000)   # This is not recomment using wait_for_timeout , but to see the prompt we can use
        print(f"Dialog Message: {dialog.message}")
        dialog.dismiss()

    page.once("dialog",handle_dialog)
    page.goto("https://demoqa.com/alerts")
    page.locator("#confirmButton").click()

@pytest.mark.skip
def test_alert_prompt(page) -> None:

    def handle_dialog(dialog):
        page.wait_for_timeout(3000)
        print(f"Dialog Message:{dialog.message}")
        dialog.accept("hello") # Send input to prompt and accept

    page.once("dialog", handle_dialog)
    page.goto("https://demoqa.com/alerts")

@pytest.mark.skip
def test_handling_frames(page)->None:
    pass

def test_capturing_screenshot(page)->None:
    page.goto("https://demoqa.com/alerts")

    # Element screenshot
    confirm_button = page.locator("#confirmButton")
    confirm_button.screenshot(path='confirmbtn.png')
    confirm_button.click()


    # page screenshot
    page.screenshot(path="screenshot1.png")




