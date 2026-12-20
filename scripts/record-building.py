"""Frame capture for the building-mode GIF: one floor per project, an agent arriving by the lift,
another leaving by it, a raised hand and an error, each on its own floor.

Same method as record-hero.py: a frozen Playwright clock and a scripted feed, so every frame is exact.

    node bin/cubicle.js --port 3399 --source examples/feed.json &      # /api/feed is intercepted
    python scripts/record-building.py http://127.0.0.1:3399 /tmp/building [pixel|plaza|space]
    ffmpeg -framerate 25 -i /tmp/building/f%04d.png -vf "fps=12.5,scale=900:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" docs/building.gif
"""
import json, os, sys, datetime
from playwright.sync_api import sync_playwright

BASE, OUT = sys.argv[1], sys.argv[2]
THEME = sys.argv[3] if len(sys.argv) > 3 else 'pixel'
W, H, FPS = 1280, 720, 25
STEP = 1000 // FPS
WARMUP, LENGTH = 10.5, 22.0
os.makedirs(OUT, exist_ok=True)

def state(t):
    a = [  # id, name, project, department, status, task
        ('ceo', 'CEO', 'web-app', 'Management', 'running', {'id': 'WEB-12', 'title': 'Plan the release'}),
        ('web', 'WebDev', 'web-app', 'Engineering', 'running', 'Edit checkout.tsx'),
        ('des', 'Designer', 'web-app', 'Engineering', 'running', 'Edit hero.fig'),
        ('be', 'Backend', 'api', 'Engineering', 'running', 'Bash: npm test'),
        ('qa', 'QA', 'api', 'Quality', 'idle', None),
        ('doc', 'Writer', 'docs', 'Content', 'running', 'Edit guide.md'),
    ]
    if t >= 12: a.append(('rev', 'Reviewer', 'api', 'Engineering', 'running', 'Read pull request'))   # arrives by the lift
    if t >= 12: a = [x for x in a if x[0] != 'doc']                                                  # leaves by it, a few seconds later
    if t >= 20: a = [x[:4] + ('waiting', 'Allow: git push to main?') if x[0] == 'web' else x for x in a]
    if t >= 24: a = [x[:4] + ('error', None) if x[0] == 'be' else x for x in a]
    agents = []
    for i, (aid, name, proj, dept, st, task) in enumerate(a):
        d = {'id': aid, 'name': name, 'role': dept, 'project': proj, 'department': dept, 'status': st, 'since': i}
        if task: d['task'] = task
        if st == 'error': d['error'] = 'Tests failed: 3 of 41'
        agents.append(d)
    return {'company': 'Acme Labs', 'agents': agents}

HANDOVER = ("() => { const d = window.CubicleDebug, now = performance.now() / 1000, all = [...d.sprites.values()];"
            " const a = all.find(s => s.name === 'WebDev'), b = all.find(s => s.name === 'Designer'); if (!a || !b) return false;"
            " const dy = a.desk[1] - a.desk.base[1]; a.meetUntil = b.meetUntil = now + 9; a.meetSpot = [20.4, 11.3 + dy]; b.meetSpot = [22.4, 11.3 + dy]; return true; }")
vt = 0.0
def on_feed(route):
    route.fulfill(status=200, content_type='application/json', body=json.dumps(state((int(vt * 1000) // 4000) * 4)))

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None)
    ctx = browser.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, timezone_id='Europe/Istanbul', locale='en-US')
    T0 = datetime.datetime(2026, 12, 21, 10, 30, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=3)))
    ctx.clock.install(time=T0)
    ctx.clock.pause_at(T0 + datetime.timedelta(milliseconds=1))
    page = ctx.new_page()
    page.route('**/api/feed/**', on_feed)
    page.goto(f'{BASE}/?lang=en&layout=side&building=on&debug&theme={THEME}')
    page.wait_for_timeout(500)
    total, first, n = int((WARMUP + LENGTH) * 1000 / STEP), int(WARMUP * 1000 / STEP), 0
    done = set()
    for i in range(total):
        before = vt
        vt = (i + 1) * STEP / 1000
        page.clock.run_for(STEP)
        if int(before * 1000) // 4000 != int(vt * 1000) // 4000:
            page.wait_for_timeout(80); page.clock.run_for(0)
        # a hand-over: two agents of one floor walk to its meeting room
        if 'handover' not in done and vt >= 13.0 and page.evaluate(HANDOVER) is not False:
            done.add('handover')
        if i >= first:
            page.screenshot(path=f'{OUT}/f{n:04d}.png'); n += 1
    print('frames', n)
    browser.close()
