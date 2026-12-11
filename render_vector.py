import sys, asyncio, glob, os
from playwright.async_api import async_playwright
D=sys.argv[1]; cards=sorted(os.path.basename(f)[:-5] for f in glob.glob(D+"/card[0-9].html"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
        for n in cards:
            await pg.goto(f"file://{D}/{n}.html"); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"{D}/{n}@2x.png", full_page=False)
            await pg.emulate_media(media="screen")
            await pg.pdf(path=f"{D}/{n}.pdf", width="1080px", height="1350px", print_background=True, margin={"top":"0","right":"0","bottom":"0","left":"0"}, page_ranges="1")
            print("ok", n)
        await b.close()
asyncio.run(main())
