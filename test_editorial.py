from pathlib import Path
from playwright.sync_api import sync_playwright
import json
D=Path(__file__).resolve().parent
html=(D/'index.html').read_text(); results=[]
def check(name, condition):
 results.append({'test':name,'pass':bool(condition)});print(name,bool(condition))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html);page.wait_for_timeout(200)
 check('Single visible hero action',page.locator('.hero .actions button:visible').count()==1)
 check('Existing wordmark retained',page.locator('.top .wordmark').inner_text().startswith('PRIZMABRIXX'))
 check('Original image loads',page.locator('.heroimage img').evaluate('(i)=>i.complete&&i.naturalWidth>0'))
 check('Search below hero on home',page.locator('#editorialSearchSlot #globalSearchForm').count()==1)
 page.locator('.hero .primary').click();check('Primary action opens finder',page.locator('#finder').is_visible())
 check('Search restored in header',page.locator('.top #globalSearchForm').count()==1)
 page.locator('#globalSearch').fill('coffee');page.locator('#globalSearchForm button').click();check('Search still functional after moving',page.locator('#builder').is_visible() and page.evaluate('currentMatches().length>0'))
 page.evaluate('go("home")');check('Search returns below hero',page.locator('#editorialSearchSlot #globalSearchForm').count()==1)
 page.locator('#browseKits').click();page.wait_for_timeout(600);check('Curated kit shortcut still works',page.locator('#collections').is_visible() and page.evaluate('scrollY>0'))
 check('No JavaScript errors',not errors)
 for w,h,f in [(1440,1000,'home-desktop.png'),(390,844,'home-mobile.png')]:
  q=b.new_page(viewport={'width':w,'height':h});q.set_content(html);q.wait_for_timeout(200);q.screenshot(path=str(D/f));q.close()
 b.close()
(D/'editorial-test-results.json').write_text(json.dumps(results,indent=2))
assert all(r['pass'] for r in results)
