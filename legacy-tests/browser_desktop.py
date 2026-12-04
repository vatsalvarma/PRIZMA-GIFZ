from playwright.sync_api import sync_playwright
from pathlib import Path
from PIL import Image
import json, tempfile
path=str(Path(__file__).resolve().parent.parent/'frontend/public/v31.html'); errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'],timeout=10000)
 page=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(Path(path).read_text(),wait_until='domcontentloaded'); print('cards',page.locator('#collections article').count(),'errors',errors,flush=True); assert page.locator('#collections article').count()==12
 page.screenshot(path=str(Path(__file__).resolve().parent.parent/'desktop-preview.png'))
 page.locator('#nav [data-go=finder]').click();page.locator('#budget').fill('799');page.locator('#finderForm button').click();assert page.locator('#results article').count()>0
 page.locator('#results article button').first.click();assert page.locator('#builder').is_visible()
 page.locator('#builderQty').fill('100');assert '100 kits' in page.locator('#kitSummary').inner_text()
 page.locator('#builderQty').fill('49');assert '50–100,000' in page.locator('#kitSummary').inner_text();page.locator('#builderQty').fill('50')
 page.locator('#nav [data-go=studio]').click();page.locator('#artBrand').fill('TEST BRAND');assert 'TEST BRAND' in page.locator('#mock').inner_text()
 im='/tmp/gifz-test.png';Image.new('RGBA',(100,100),'#aabbcc').save(im)
 page.locator('#logo').set_input_files(im);page.wait_for_function("document.querySelector('#mock image')!==null")
 page.locator('#refImages').set_input_files(im);page.wait_for_function("document.querySelectorAll('#refs img').length===1")
 with page.expect_download() as dl:page.locator('#exportProof').click()
 assert dl.value.suggested_filename.endswith('.png')
 page.locator('#saveArt').click();page.locator('#playPromo').click();page.wait_for_timeout(200)
 with page.expect_download(timeout=15000) as dl:page.locator('#recordPromo').click()
 assert dl.value.suggested_filename.endswith('.webm')
 page.locator('#nav [data-go=quote]').click();
 for id,val in {'company':'Demo Ltd','contact':'Demo buyer','email':'test@example.com','city':'Hyderabad'}.items():page.locator('#'+id).fill(val)
 page.locator('#ack').check();page.locator('#quoteForm button[value="Purchase request"]').click();assert 'Submitted' in page.locator('#customerOrders').inner_text()
 page.locator('#nav [data-go=ops]').click();page.locator('[data-next="Quote reviewed"]').click();page.locator('[data-publish]').click();assert 'Artwork review' in page.locator('#opsOrders').inner_text()
 page.locator('#nav [data-go=customer]').click();page.locator('[data-approve]').click();page.locator('#customerOrders [data-next="Purchase requested"]').click()
 page.locator('#programName').fill('Annual onboarding');page.locator('#nextDate').fill('2099-01-01');page.locator('#recurringForm button').click();assert 'Annual onboarding' in page.locator('#programs').inner_text()
 page.locator('#supportText').fill('Please check delivery');page.locator('#supportForm button').click();assert 'Please check delivery' in page.locator('#customerTickets').inner_text()
 page.locator('#nav [data-go=ops]').click();page.locator('[data-next="Production"]').click();page.locator('[data-next="Quality checked"]').click();page.once('dialog',lambda d:d.accept('DEMO123'));page.locator('[data-ship]').click();page.locator('[data-next="Delivered"]').click();assert 'Delivered' in page.locator('#opsOrders').inner_text();page.locator('[data-ticket]').click();assert 'Resolved' in page.locator('#opsTickets').inner_text()
 print('Desktop journey passed; page errors:',errors,flush=True)
 assert not errors
 b.close()
