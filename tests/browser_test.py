"""Run with a static server at URL (default localhost:8765). Requires Playwright + Chromium."""
from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright,expect
from PIL import Image
from io import BytesIO
ROOT=Path(__file__).resolve().parents[1]
URL=os.getenv('PLAYBOOK_URL','http://127.0.0.1:8765')
PROMPT=(ROOT/'master-prompt.txt').read_text()
results=[]
def passed(name): results.append(name); print('PASS',name)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
    for width in [375,390,430,768,1024,1440]:
        context=browser.new_context(viewport={'width':width,'height':844 if width<640 else 1000},device_scale_factor=1, reduced_motion='reduce',permissions=['clipboard-read','clipboard-write'])
        page=context.new_page()
        errors=[]; failed=[]; responses=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
        page.on('requestfailed', lambda req:failed.append(req.url))
        page.on('response', lambda res:responses.append((res.url,res.status)))
        nav=page.goto(URL,wait_until='networkidle')
        expect(page.locator('h1')).to_contain_text('The Hackathon')
        assert nav.status==200
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'overflow at {width}'
        assert page.locator('.resource').count()==12
        assert page.locator('input[type=checkbox]').count()==21
        assert page.locator('.brand img').evaluate('(img)=>img.complete && img.naturalWidth>0')
        assert page.locator('.creator .avatar').evaluate('(img)=>{img.loading="eager";return true}')
        page.locator('.creator').scroll_into_view_if_needed()
        expect(page.locator('.creator .avatar')).to_be_visible()
        assert page.locator('.creator .avatar').evaluate('(img)=>img.complete && img.naturalWidth>0')
        page.evaluate('window.scrollTo(0,1000)')
        assert abs(page.locator('.top').bounding_box()['y'])<=1
        page.evaluate('window.scrollTo(0,0)')
        assert not errors and not failed and all(status<400 for _,status in responses),(errors,failed,responses)
        passed(f'{width}px responsive header, resources, profile images, no overflow/console/network errors')
        if width in (390,1440):
            shot=page.screenshot(full_page=True,animations='disabled')
            Image.open(BytesIO(shot)).convert('RGB').save(ROOT/'docs'/('mobile-390.webp' if width==390 else 'desktop-1440.webp'),quality=83,method=6)
            page.screenshot(path=str(ROOT/'docs'/f'viewport-{width}.png'))
        if width==390:
            page.get_by_role('button',name='Copy Master Prompt').click()
            expect(page.get_by_role('button',name='Copied!').first).to_be_visible()
            assert page.evaluate('navigator.clipboard.readText()')==PROMPT
            passed('hero clipboard preserves complete Markdown')
            page.wait_for_timeout(2900)
            page.get_by_role('button',name='Copy Prompt',exact=True).click()
            assert page.evaluate('navigator.clipboard.readText()')==PROMPT
            passed('prompt card clipboard exact')
            expect(page.locator('#expand')).to_have_attribute('aria-expanded','false')
            page.locator('#expand').click()
            expect(page.locator('#expand')).to_have_attribute('aria-expanded','true')
            assert page.locator('#prompt-content').evaluate('(x)=>x.scrollHeight===x.clientHeight')
            page.locator('#expand').click()
            expect(page.locator('#expand')).to_have_attribute('aria-expanded','false')
            passed('expand/collapse')
            with page.expect_download() as dl:
                page.get_by_role('link',name='Download .txt').click()
            assert Path(dl.value.path()).read_text()==PROMPT
            passed('exact text download')
            page.locator('#manual-copy').click()
            expect(page.locator('#manual')).to_be_visible()
            assert page.locator('#manual-text').input_value()==PROMPT
            passed('manual copy fallback')
            for cat,count in [('starter',2),('ui',2),('ai',3),('backend',2),('learning',3),('all',12)]:
                page.locator(f'[data-filter={cat}]').click()
                assert page.locator('.resource:visible').count()==count
                expect(page.locator(f'[data-filter={cat}]')).to_have_attribute('aria-pressed','true')
            passed('all six resource filters')
            links=page.locator('.resource a').evaluate_all('(links)=>links.map(a=>a.href)')
            expected={'https://github.com/'+r['repo'] for r in json.loads((ROOT/'resources.json').read_text())}
            assert set(links)==expected
            assert page.locator('a[href="https://www.instagram.com/productwithsasi/"]').count()==1
            assert page.locator('a[href="https://linkedin.openinapp.co/f9dyq"]').count()==2
            passed('all resource and creator link targets match verified/intended URLs')
            page.locator('#task-1-1').check()
            page.locator('#task-2-1').check()
            expect(page.locator('#percentage')).to_have_text('10%')
            expect(page.locator('#completed')).to_have_text('2 of 21 tasks completed')
            page.reload(wait_until='networkidle')
            assert page.locator('#task-1-1').is_checked()
            assert page.locator('#task-2-1').is_checked()
            expect(page.locator('#percentage')).to_have_text('10%')
            passed('checklist percentage and localStorage persistence')
            for c in page.locator('.phase input').all():
                c.check()
            expect(page.locator('#percentage')).to_have_text('100%')
            expect(page.locator('#progress-track')).to_have_attribute('aria-valuenow','100')
            page.locator('#reset').click()
            expect(page.locator('#percentage')).to_have_text('0%')
            page.reload()
            assert page.locator('input[type=checkbox]:checked').count()==0
            passed('100% completion, reset and persistence of reset')
            assert not errors and not failed,(errors,failed)
        context.close()
    context=browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
    page=context.new_page()
    page.add_init_script("""Object.defineProperty(navigator,'clipboard',{get(){return undefined}});document.execCommand=()=>false;Object.defineProperty(window,'localStorage',{get(){throw new Error('disabled')}});""")
    page.goto(URL,wait_until='networkidle')
    page.get_by_role('button',name='Copy Master Prompt').click()
    expect(page.locator('#manual')).to_be_visible()
    assert page.locator('#manual-text').input_value()==PROMPT
    expect(page.locator('#storage-note')).to_contain_text('Local storage is unavailable')
    page.locator('#task-1-1').check()
    expect(page.locator('#percentage')).to_have_text('5%')
    passed('blocked clipboard/storage degradation')
    context.close()
    browser.close()
(ROOT/'docs'/'qa-results.json').write_text(json.dumps({'passed':len(results),'checks':results},indent=2)+'\n')
print(f'{len(results)} tests passed')
