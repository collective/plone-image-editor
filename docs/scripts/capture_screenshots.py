# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pillow",
#     "playwright",
# ]
# ///
"""Capture the screenshots of the documentation, in Volto and Plone Aurora.

Start the backend, the Volto frontend, and the Plone Aurora frontend first
(``make backend-create-site``, ``make backend-start``, ``make volto-start``,
``make aurora-start``), then run ``make docs-screenshots`` from the
repository root.

The script prepares its content through the REST API: an Image, ``Summer
sale``, whose design has three layers. The browser only opens screens and
photographs them. The window is 1180 pixels wide, and each image is scaled
down to 740 pixels, as the Plone documentation style guide asks.
"""

from base64 import b64encode
from io import BytesIO
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from playwright.sync_api import Locator
from playwright.sync_api import Page
from playwright.sync_api import sync_playwright
from urllib.parse import quote

import hashlib
import hmac
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
import uuid


BACKEND = os.environ.get("BACKEND_URL", "http://localhost:8080/Plone")
VOLTO = os.environ.get("VOLTO_URL", "http://localhost:3000")
AURORA = os.environ.get("AURORA_URL", "http://localhost:3100")
USERNAME = os.environ.get("PLONE_USERNAME", "admin")
PASSWORD = os.environ.get("PLONE_PASSWORD", "admin")
# Plone Aurora signs its session cookie with COOKIE_SECRET, "default" if unset.
COOKIE_SECRET = os.environ.get("COOKIE_SECRET", "default")

CONTENT_ID = "summer-sale"
VIEWPORT = {"width": 1180, "height": 820}
WIDTH = 740
TIMEOUT = 60_000
OUTPUT = Path(__file__).parents[1] / "docs" / "_static" / "screenshots"

#: Turns off transitions, animations and the blinking caret, so two runs give
#: the same images.
STABILIZE = """
*, *::before, *::after {
    animation-duration: 0s !important;
    animation-delay: 0s !important;
    transition-duration: 0s !important;
    transition-delay: 0s !important;
    caret-color: transparent !important;
}
"""


def api(method: str, path: str, token: str, body: dict | None = None) -> dict:
    """Call the REST API of the site.

    :param method: The HTTP method.
    :param path: The path, relative to the site.
    :param token: The JSON Web Token of the user.
    :param body: The JSON body of the request, if any.
    :returns: The JSON response, or an empty dictionary.
    """
    request = urllib.request.Request(  # noqa: S310
        f"{BACKEND}{path}",
        data=json.dumps(body).encode() if body is not None else None,
        method=method,
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    with urllib.request.urlopen(request) as response:  # noqa: S310
        data = response.read()
    return json.loads(data) if data else {}


def get_token() -> str:
    """Log in to the Plone site through the REST API.

    :returns: The JSON Web Token of the user.
    """
    request = urllib.request.Request(  # noqa: S310
        f"{BACKEND}/@login",
        data=json.dumps({"login": USERNAME, "password": PASSWORD}).encode(),
        headers={"Accept": "application/json", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:  # noqa: S310
        return json.load(response)["token"]


def sign_cookie(value: str | dict[str, str]) -> str:
    """Sign a cookie value as ``@plone/react-router`` does.

    :param value: The value to keep in the cookie.
    :returns: The signed value.
    """
    encoded = b64encode(json.dumps(value).encode()).decode()
    digest = hmac.new(COOKIE_SECRET.encode(), encoded.encode(), hashlib.sha256)
    signature = b64encode(digest.digest()).decode().rstrip("=")
    return quote(f"{encoded}.{signature}", safe="")


def aurora_cookies(token: str, url: str) -> list[dict]:
    """The cookies of a login in Plone Aurora.

    Each version of Plone Aurora ignores the cookies of the others.

    :param token: The JSON Web Token of the user.
    :param url: The address of the site.
    :returns: The cookies, for ``add_cookies`` of a browser context.
    """
    session = str(uuid.uuid4())
    values = {
        "aurora_auth": {"token": token, "session": session},
        "aurora_auth_session": session,
        # The only cookie, before Plone Aurora renamed it
        "auth_seven": token,
    }
    return [
        {
            "name": name,
            "value": sign_cookie(value),
            "url": url,
            "httpOnly": True,
            "sameSite": "Lax",
        }
        for name, value in values.items()
    ]


def landscape() -> bytes:
    """Draw the picture of the example: a sunset over hills and the sea.

    :returns: The PNG bytes of a 1200 by 675 pixels picture.
    """
    width, height = 1200, 675
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)
    top, bottom = (28, 64, 120), (247, 160, 98)
    for y in range(height):
        ratio = y / height
        color = tuple(
            round(a + (b - a) * ratio) for a, b in zip(top, bottom, strict=True)
        )
        draw.line([(0, y), (width, y)], fill=color)
    draw.ellipse((760, 250, 960, 450), fill=(255, 214, 120))
    draw.polygon(
        [(0, 470), (180, 330), (360, 450), (560, 300), (800, 470), (0, 470)],
        fill=(62, 54, 92),
    )
    draw.polygon(
        [(500, 470), (760, 360), (1000, 440), (1200, 340), (1200, 470)],
        fill=(84, 70, 110),
    )
    draw.rectangle((0, 470, width, height), fill=(36, 82, 128))
    for y in range(490, height, 26):
        draw.line([(860 - (y - 470), y), (860 + (y - 470), y)], fill=(250, 196, 120))
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def design(picture: str) -> dict:
    """The design of the example: the picture, a star and a headline.

    :param picture: The data URL of the picture.
    :returns: The design, as the ``image_design`` field stores it.
    """
    return {
        "version": 1,
        "width": 1200,
        "height": 675,
        "background": "#ffffff",
        "layers": [
            {
                "id": "photo",
                "type": "image",
                "name": "Sunset",
                "x": 0,
                "y": 0,
                "width": 1200,
                "height": 675,
                "src": picture,
            },
            {
                "id": "star",
                "type": "shape",
                "name": "Star",
                "shape": "star",
                "x": 70,
                "y": 60,
                "width": 150,
                "height": 150,
                "fill": "#ffd23f",
                "stroke": "#ffffff",
                "strokeWidth": 4,
            },
            {
                "id": "headline",
                "type": "text",
                "name": "Summer sale",
                "text": "Summer sale",
                "x": 240,
                "y": 80,
                "width": 720,
                "height": 120,
                "fontFamily": "Georgia, serif",
                "fontSize": 96,
                "bold": True,
                "color": "#ffffff",
                "align": "center",
            },
        ],
    }


def prepare(token: str) -> None:
    """Create the Image of the example, replacing an older one.

    :param token: The JSON Web Token of the user.
    """
    try:
        api("DELETE", f"/{CONTENT_ID}", token)
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
    picture = landscape()
    data_url = f"data:image/png;base64,{b64encode(picture).decode()}"
    api(
        "POST",
        "",
        token,
        {
            "@type": "Image",
            "id": CONTENT_ID,
            "title": "Summer sale",
            "image": {
                "data": b64encode(picture).decode(),
                "encoding": "base64",
                "filename": "summer-sale.png",
                "content-type": "image/png",
            },
            "image_design": design(data_url),
        },
    )


def save(page: Page, name: str, element: Locator | None = None) -> None:
    """Take a screenshot and scale it to the documentation width.

    :param page: The browser page.
    :param name: The file name, without extension.
    :param element: The element to photograph, or the whole window.
    """
    path = OUTPUT / f"{name}.png"
    page.add_style_tag(content=STABILIZE)
    page.mouse.move(0, 0)
    page.wait_for_timeout(800)
    (element or page).screenshot(path=path)
    with Image.open(path) as image:
        if image.width > WIDTH:
            height = round(image.height * WIDTH / image.width)
            image = image.resize((WIDTH, height), Image.Resampling.LANCZOS)
        image.save(path, optimize=True)
    print(f"Saved {path.name}")


def open_editor(page: Page) -> Locator:
    """Open the image editor from the image field.

    :param page: The browser page, on the edit form of the example.
    :returns: The dialog of the editor.
    """
    page.get_by_role("button", name="Edit image").click()
    dialog = page.locator("dialog.ie-editor")
    dialog.locator(".ie-page").wait_for()
    page.wait_for_timeout(1500)
    return dialog


def select_layer(dialog: Locator, name: str) -> None:
    """Select a layer in the layers list.

    :param dialog: The dialog of the editor.
    :param name: The start of the name of the layer.
    """
    layers = dialog.get_by_role("navigation", name="Layers")
    layers.get_by_role("button", name=name).first.click()


def volto(page: Page) -> None:
    """Capture the editor and the control panel in Volto.

    :param page: A browser page logged in to Volto.
    """
    page.goto(f"/{CONTENT_ID}/edit", wait_until="networkidle")
    dialog = open_editor(page)
    select_layer(dialog, "Summer sale")
    save(page, "volto-editor")

    select_layer(dialog, "Sunset")
    dialog.get_by_role("button", name="Crop", exact=True).click()
    page.wait_for_timeout(500)
    save(page, "editor-crop")
    page.keyboard.press("Escape")

    select_layer(dialog, "Sunset")
    dialog.get_by_role("button", name="Magic wand & eraser").click()
    page.wait_for_timeout(500)
    save(page, "editor-background")
    page.keyboard.press("Escape")

    # Save the design, so the image field shows the flattened image.
    dialog.get_by_role("button", name="Save", exact=True).click()
    dialog.wait_for(state="detached")
    page.locator("#toolbar-save").click()
    page.wait_for_url(f"**/{CONTENT_ID}")

    page.goto(f"/{CONTENT_ID}/edit")
    page.get_by_role("button", name="Edit image").wait_for()
    save(page, "volto-image-field")

    page.goto("/controlpanel/image-editor")
    page.get_by_text("Background removal").first.wait_for()
    save(page, "volto-control-panel")


def aurora(page: Page) -> None:
    """Capture the editor and the control panel in Plone Aurora.

    :param page: A browser page logged in to Plone Aurora.
    """
    # The button works once the page is hydrated.
    page.goto(f"/@@edit/{CONTENT_ID}", wait_until="networkidle")
    page.get_by_role("button", name="Edit image").wait_for()
    save(page, "aurora-image-field")

    dialog = open_editor(page)
    select_layer(dialog, "Summer sale")
    save(page, "aurora-editor")
    page.keyboard.press("Escape")

    page.goto("/@@controlpanel/image-editor", wait_until="networkidle")
    page.get_by_text("Background removal").first.wait_for()
    save(page, "aurora-control-panel")


def main() -> None:
    """Prepare the example, then capture both frontends."""
    OUTPUT.mkdir(parents=True, exist_ok=True)
    token = get_token()
    prepare(token)
    # The browser of the Playwright version this script runs with.
    subprocess.run(
        [sys.executable, "-m", "playwright", "install", "chromium"], check=True
    )
    only = set(sys.argv[1:]) or {"volto", "aurora"}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        if "volto" in only:
            context = browser.new_context(viewport=VIEWPORT, base_url=VOLTO)
            context.set_default_timeout(TIMEOUT)
            context.add_cookies([{"name": "auth_token", "value": token, "url": VOLTO}])
            volto(context.new_page())
        if "aurora" in only:
            context = browser.new_context(viewport=VIEWPORT, base_url=AURORA)
            context.set_default_timeout(TIMEOUT)
            context.add_cookies(aurora_cookies(token, AURORA))
            aurora(context.new_page())
        browser.close()


if __name__ == "__main__":
    main()
