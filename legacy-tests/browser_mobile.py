from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'],timeout=8000)
 m=b.new_page(viewport={'width':390,'height':844},is_mobile=True,device_scale_factor=1)
 m.set_content(Path(Path(__file__).resolve().parent.parent/'frontend/public/v31.html').read_text(),wait_until='domcontentloaded')
 w={}
 for v in ['home','finder','builder','studio','quote','customer','ops']:
  m.locator('#nav [data-go='+v+']').click();w[v]=m.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
 print(w,flush=True);assert max(w.values())==0
 m.locator('#nav [data-go=home]').click();m.screenshot(path=str(Path(__file__).resolve().parent.parent/'mobile-preview.png'));b.close()
