"""Offline browser checks for the public calendar and store. No emails are sent."""
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json
import os
import tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PREFIX = '/gaiarobotica-new.github.io/'
OUT = Path(tempfile.gettempdir()) / 'gaia-2027-review'
OUT.mkdir(exist_ok=True)

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def do_GET(self):
        if not self.path.startswith(PREFIX):
            self.send_error(404)
            return
        self.path = '/' + self.path.removeprefix(PREFIX)
        super().do_GET()
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}{PREFIX}'
events = json.loads((ROOT / 'data/agenda.json').read_text(encoding='utf-8'))['events']
members = json.loads((ROOT / 'data/team.json').read_text(encoding='utf-8'))['members']
assert len({e['id'] for e in events}) == len(events) == 44
assert next(m for m in members if m['name'] == 'Maria Cecília')['status'] == 'former'
failures = []
checks = []
try:
    with sync_playwright() as pw:
        executable = os.environ.get('GAIA_BROWSER_PATH')
        browser = pw.chromium.launch(executable_path=executable)
        page = browser.new_page(viewport={'width':1440,'height':960}, reduced_motion='reduce')
        page.route('**/*', lambda route: route.continue_() if route.request.url.startswith(base) else route.abort())
        page.on('pageerror', lambda err: failures.append(str(err)))
        page.on('response', lambda r: failures.append(f'{r.status}: {r.url}') if r.url.startswith(base) and r.status >= 400 else None)
        page.clock.install(time=datetime(2027, 2, 14, 12, tzinfo=timezone.utc))
        page.goto(base+'paginas/agenda.html')
        assert page.locator('.agenda-event').count() == 44
        assert page.locator('.agenda-event[data-start="2027-02-13"]:visible').count() == 1
        page.locator('#agenda-period').select_option('all')
        assert page.locator('.agenda-event:visible').count() == 44
        page.locator('#agenda-query').fill('matricula')
        assert page.locator('.agenda-event:visible').count() > 0
        page.locator('#agenda-semester').select_option('2027/2')
        assert page.locator('.agenda-event:visible').evaluate_all("(e)=>e.every(x=>x.dataset.semester==='2027/2')")
        page.locator('#agenda-deadlines').check()
        assert page.locator('.agenda-event:visible').evaluate_all("(e)=>e.every(x=>x.dataset.deadline==='true')")
        page.locator('#agenda-query').fill('nuncaencontrado')
        assert page.locator('#agenda-empty').is_visible()
        page.locator('#agenda-reset').click()
        assert page.locator('.agenda-event:visible').count() == 44
        checks.append('44 calendar events, date ranges, accent-insensitive search, semester, deadlines, empty/reset')
        for width in (320,390,768,900,1440):
            page.set_viewport_size({'width':width,'height':960})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), f'Agenda overflow: {width}'
        page.screenshot(path=str(OUT/'agenda-desktop.png'))
        page.set_viewport_size({'width':390,'height':844})
        page.screenshot(path=str(OUT/'agenda-mobile.png'))
        checks.append('Agenda: five responsive widths')
        page.goto(base+'index.html')
        assert not page.locator('.members-grid').get_by_text('Maria Cecília', exact=True).count()
        page.goto(base+'paginas/ex-membros.html')
        assert page.locator('.exmembros-grid').get_by_text('Maria Cecília', exact=True).count()==1
        checks.append('Maria Cecília appears only in former-members list')
        page.goto(base+'paginas/aprenda.html')
        assert page.locator('.learn-card').count() == 10
        assert '10 guias' in page.locator('.learn-library-header').inner_text()
        page.locator('#article-search').fill('arduino')
        assert page.locator('.learn-card:visible').count()>0
        checks.append('Aprenda count and search')
        page.goto(base+'loja/index.html')
        assert page.locator('.product-card').count()==3
        for i in range(12):
            page.evaluate('window.scrollTo(0,document.body.scrollHeight)')
            page.evaluate('window.scrollTo(0,0)')
        assert page.locator('.product-card').count()==3
        page.locator('#product-search').fill('arduino')
        assert page.locator('.product-card').count()==1
        page.locator('[data-filter="adesivo"]').click()
        assert page.locator('#product-empty').is_visible()
        page.locator('#reset-products').click()
        assert page.locator('.product-card').count()==3
        page.locator('[data-filter="adesivo"]').click()
        assert page.locator('.product-card').count()==1
        page.locator('.product-card summary').click()
        assert page.locator('.product-card details').get_attribute('open') is not None
        page.locator('[data-add="adesivo"]').click()
        assert page.locator('#cart-dialog').is_visible()
        page.locator('[data-qty="adesivo"][data-delta="1"]').click()
        assert page.locator('#cart-count').inner_text()=='2'
        page.keyboard.press('Escape')
        page.reload()
        assert page.locator('#cart-count').inner_text()=='2'
        page.locator('#cart-toggle').click()
        page.locator('#order-form input[name="name"]').fill('Teste local GAIA')
        page.locator('#order-form input[name="email"]').fill('teste@example.invalid')
        page.evaluate("document.addEventListener('click',e=>{if(e.target.closest('a[href^=\"mailto:\"]'))e.preventDefault()},true)")
        page.locator('#checkout-btn').click()
        assert page.locator('#order-result').is_visible()
        assert 'Adesivos' in page.locator('#order-result textarea').input_value()
        assert page.locator('#cart-count').inner_text()=='2'
        page.keyboard.press('Escape')
        theme = page.locator('html').get_attribute('data-theme')
        page.locator('#theme-toggle').click()
        page.reload()
        assert page.locator('html').get_attribute('data-theme') != theme
        checks.append('Store: finite catalog, search/filter/reset, details, persistent cart, quantity, email draft, theme')
        for width in (320,390,768,900,1440):
            page.set_viewport_size({'width':width,'height':900})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), f'Shop overflow: {width}'
        page.locator('#produtos').scroll_into_view_if_needed()
        page.screenshot(path=str(OUT/'shop-desktop.png'))
        page.set_viewport_size({'width':390,'height':844})
        page.locator('#produtos').scroll_into_view_if_needed()
        page.screenshot(path=str(OUT/'shop-mobile.png'))
        checks.append('Shop: five responsive widths')
        browser.close()
finally:
    server.shutdown()
assert not failures, failures
for check in checks:
    print('PASS:',check)
print('Screenshots:',OUT)
