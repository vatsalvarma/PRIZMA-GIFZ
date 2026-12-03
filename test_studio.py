from pathlib import Path
from playwright.sync_api import sync_playwright
import json, tempfile
from PIL import Image
D=Path(__file__).resolve().parent
results=[]
def check(name,cond):
 results.append({'test':name,'pass':bool(cond)});print(name, bool(cond),flush=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']); pg=b.new_page(viewport={'width':1440,'height':1050},accept_downloads=True); errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.set_content((D/'index.html').read_text());pg.wait_for_timeout(500)
 check('Default live scene visible',pg.locator('#sceneSvg').count()==1)
 check('All six surfaces present',pg.locator('[data-scene-surface]').count()==6)
 pg.locator('#artBrand').fill('NOVA STUDIO');pg.locator('#artMessage').fill('Thank you for growing with us');pg.locator('#applyBrand').click();check('Brand propagated across six surfaces',pg.locator('#sceneSvg text').all_text_contents().count('NOVA STUDIO')==6)
 pg.locator('#sceneLabel').check();pg.locator('#sceneTint').check();check('Coffee label present',pg.locator('#sceneSvg').get_by_text('COFFEE • 250 g').count()==1)
 pg.locator('[data-scene-surface="rigid"]').click();pg.locator('#artFinish').select_option('foil');pg.locator('#artScale').fill('90');pg.locator('#artMessage').fill('Thoughtfully made for you');check('Box selected and personalised',pg.locator('#artMessage').input_value()=='Thoughtfully made for you')
 pg.locator('#sceneDetail').click();check('Detail crop changes viewBox',pg.locator('#sceneSvg').get_attribute('viewBox')!='0 0 1536 1024');pg.locator('#sceneWide').click();check('Wide view restored',pg.locator('#sceneSvg').get_attribute('viewBox')=='0 0 1536 1024')
 pg.locator('#studio').screenshot(path=str(D/'studio-desktop.png'))
 with pg.expect_download() as dl:pg.locator('#exportProof').click()
 dl.value.save_as(str(D/'sample-branded-concept.png'));check('Scene export 2304x1536',Image.open(D/'sample-branded-concept.png').size==(2304,1536))
 with tempfile.TemporaryDirectory() as td:
  im=Image.new('RGBA',(300,100),(0,0,0,0));from PIL import ImageDraw;ImageDraw.Draw(im).rectangle((10,10,280,90),fill='#cc7733');f=Path(td)/'logo.png';im.save(f)
  pg.locator('#logo').set_input_files(str(f));pg.wait_for_timeout(350);check('Uploaded logo layer appears',pg.locator('#sceneSvg image').count()==2)
 pg.locator('#saveArt').click();check('Artwork revision saved',pg.evaluate('state.revisions.length')>=1)
 pg.locator('#studioSingle').click();check('Individual product mode available',pg.locator('#proofSvg').count()==1);pg.locator('#studioAll').click();check('Whole scene restored',pg.locator('#sceneSvg').count()==1)
 pg.locator('#studio [data-go="quote"]').click();check('Quote uses scene preview',pg.locator('#quoteArt svg[aria-label="Customised coffee gift concept"]').count()==1);check('Purchase blocked for unconfirmed rates',pg.locator('#quoteForm [value="Purchase request"]').is_disabled())
 pg.locator('#nav [data-go="builder"]').click();check('Catalogue retained',pg.evaluate('DATA.products.length')==216);pg.locator('#nav [data-go="studio"]').click();check('Studio restores selected kit',pg.locator('#sceneSvg').count()==1)
 check('Desktop no JS errors',not errors); print('errors',errors)
 pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(150);check('Mobile no horizontal overflow',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'));pg.screenshot(path=str(D/'studio-mobile.png'),full_page=False)
 b.close()
(D/'test-results.json').write_text(json.dumps(results,indent=2)); print('TOTAL',sum(r['pass'] for r in results),len(results))
