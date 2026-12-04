from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parent.parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'])
 page=b.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((p/'frontend/public/v31.html').read_text())
 def check(selector,expected=None):
  n=page.locator(selector).count();assert n>0 and (expected is None or n==expected),(selector,n)
  page.locator(selector).evaluate_all("els=>els.forEach(e=>e.loading='eager')")
  page.wait_for_function('(s)=>Array.from(document.querySelectorAll(s)).every(i=>i.complete&&i.naturalWidth>0)',arg=selector)
  print(selector,n,'loaded')
 check('#collections img',12)
 page.locator('#nav [data-go=builder]').click();check('#products img',30);page.screenshot(path=str(p/'product-thumbnails-preview.png'))
 page.locator('#nav [data-go=finder]').click();page.locator('#finderForm button').click();check('#results img');page.screenshot(path=str(p/'recommendation-preview.png'))
 assert not errors,errors;b.close()
