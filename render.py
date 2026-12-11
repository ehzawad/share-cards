"""Render every <name>.html in a folder to a lossless 1080x1350 <name>.png with headless Chromium (Playwright).
usage: python render.py FOLDER          (run on a machine that allows headless Chromium; set PLAYWRIGHT_BROWSERS_PATH if needed)"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

async def main(folder):
    folder = pathlib.Path(folder).resolve()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for html in sorted(folder.glob("*.html")):
            await page.goto(html.as_uri())
            await page.wait_for_timeout(600)  # let web fonts settle
            await page.screenshot(path=str(html.with_suffix(".png")))
            print("wrote", html.with_suffix(".png"))
        await browser.close()

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "."))
