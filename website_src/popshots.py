"""Close-ups: selected states with the cross-track path (popup closed), popups at laptop sizes, phone, tablet."""
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'; O='/home/claude/website_test/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,sel in [(1920,1080,'site-3'),(1366,768,'site-6'),(1536,864,'step-4'),(1366,768,'hub')]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        pg.click(f'#wbh-module_17-{sel}-btn'); pg.wait_for_timeout(900)
        pg.screenshot(path=f'{O}pop-{w}x{h}-{sel}.png')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(900); pg.mouse.move(5,5); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{O}path-{w}x{h}-{sel}.png')
        pg.close()
    b.close()
