"""Close-ups: popup open for a step, a context card and a footer card at laptop sizes; phone with a step open."""
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'; O='/home/claude/website_test/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,sel in [(1366,768,'step-2'),(1536,864,'step-4'),(1366,768,'context-2'),(1280,720,'behind-6'),(1920,1080,'platform-2')]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        pg.click(f'#wbh-module_17-{sel}-btn'); pg.wait_for_timeout(800)
        pg.screenshot(path=f'{O}pop-{w}x{h}-{sel}.png')
        if sel=='step-2':
            pg.keyboard.press('Escape'); pg.wait_for_timeout(700); pg.screenshot(path=f'{O}closed-{w}x{h}-{sel}.png')
        pg.close()
    pg=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); pg.goto(P); pg.wait_for_timeout(2300)
    pg.tap('#wbh-module_17-step-2-btn'); pg.wait_for_timeout(700); pg.screenshot(path=f'{O}phone-step2.png', full_page=True); pg.close()
    b.close()
