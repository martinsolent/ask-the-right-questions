"""Adds the guide panel to an activity file saved from Sticky Notes, or updates the
guide wording in a file that already has one.

Usage: python3 add_guide.py input.html output.html
The wording of the guide is in guide.json, next to this script.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = json.load(open(os.path.join(HERE, 'guide.json'), encoding='utf-8'))

CSS = r'''
#guide { position: fixed; right: 0; bottom: 0; top: 0; width: var(--guide-w); z-index: 20; display: none; flex-direction: column; background: #fff; color: #222; border-left: 1px solid #ccc; box-shadow: -4px 0 14px rgba(0,0,0,.08); }
html.guide-open #guide { display: flex; }
html { --guide-w: 340px; }
html.guide-open #board { margin-right: var(--guide-w); }
#guide .gh { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 12px 14px; border-bottom: 1px solid #ddd; }
#guide h2 { margin: 0; font-size: 18px; }
#guide .gb { overflow-y: auto; padding: 12px 14px 24px; flex: 1; }
#guide p { margin: 0 0 10px; font-size: 14px; line-height: 1.45; }
#guide .progress { font-size: 13px; font-weight: 600; color: #4a5a6a; margin: 0 0 10px; }
#guide ol { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px; }
#guide li.step { border: 1px solid #d5dbe1; border-radius: 8px; padding: 10px; background: #fafbfc; }
#guide li.step.done { background: #eef7ee; border-color: #b9d9b9; }
#guide .top { display: flex; gap: 8px; align-items: flex-start; }
#guide .top input { width: 20px; height: 20px; margin: 1px 0 0; flex: none; }
#guide .top label { font-weight: 600; font-size: 15px; line-height: 1.3; cursor: pointer; }
#guide .top .time { font-weight: 400; color: #6b7480; font-size: 13px; white-space: nowrap; }
#guide .task { margin: 6px 0 8px 28px; }
#guide .acts { margin-left: 28px; display: flex; gap: 6px; flex-wrap: wrap; align-items: flex-start; }
#guide .acts button { font-size: 13px; padding: 4px 8px; }
#guide details { margin: 8px 0 0 28px; font-size: 14px; }
#guide details summary { cursor: pointer; font-weight: 600; color: #2f6fb3; }
#guide details ul { margin: 6px 0 0; padding-left: 18px; }
#guide details li { margin-bottom: 5px; line-height: 1.4; }
#guide .general { margin-top: 16px; border-top: 2px solid #d5dbe1; padding-top: 12px; }
#guide .general h3 { margin: 0 0 6px; font-size: 16px; }
#guide .general ul { margin: 0; padding-left: 18px; font-size: 14px; }
#guide .general li { margin-bottom: 5px; line-height: 1.4; }
#guide button:focus-visible, #guide summary:focus-visible, #guide input:focus-visible, #guideBtn:focus-visible { outline: 3px solid #2f7fd1; outline-offset: 2px; }
html.dark #guide { background: #1d2329; color: #e6e9ec; border-color: #3a444d; }
html.dark #guide .gh { border-color: #333b43; }
html.dark #guide .progress, html.dark #guide .top .time { color: #9aa7b3; }
html.dark #guide li.step { background: #232b32; border-color: #3a444d; }
html.dark #guide li.step.done { background: #1f2f22; border-color: #3d6a43; }
html.dark #guide details summary { color: #7db4f0; }
html.dark #guide .general { border-color: #3a444d; }
html.dark #guide button { background: #2a323a; color: #e6e9ec; border-color: #4a545e; }
@media (max-width: 700px) { html { --guide-w: min(340px, 92vw); } html.guide-open #board { margin-right: 0; } }
'''

BUTTON = '''<div class="group"><span class="label">Help</span>
    <button id="guideBtn" aria-controls="guide" aria-expanded="false">Guide</button>
  </div>
  '''

ASIDE = '''<aside id="guide" aria-label="Activity guide"><div class="gh"><h2 id="guideTitle">Guide</h2><button id="guideClose" aria-label="Close the guide">Close</button></div><div class="gb" id="guideBody"></div></aside>
<script type="application/json" id="guide-data">__DATA__</script>
<script>
document.addEventListener('DOMContentLoaded', () => {
  const data = JSON.parse(document.getElementById('guide-data').textContent);
  const root = document.documentElement, panel = document.getElementById('guide');
  const btn = document.getElementById('guideBtn'), header = document.querySelector('header');
  const body = document.getElementById('guideBody');
  const sid = (typeof starter !== 'undefined' && starter && starter.id) || 'plain';
  const DONE = 'sticky-notes-guide-done-' + sid, OPEN = 'sticky-notes-guide-open';
  let done = [];
  try { done = JSON.parse(localStorage.getItem(DONE)) || []; } catch {}
  const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); kids.forEach(k => e.append(k)); return e; };

  document.getElementById('guideTitle').textContent = data.title;
  body.append(el('p', { textContent: data.intro }));
  const progress = el('p', { className: 'progress', id: 'guideProgress' });
  progress.setAttribute('aria-live', 'polite');
  body.append(progress);
  const list = el('ol');
  const items = data.steps.map((s, i) => {
    const li = el('li', { className: 'step' });
    const box = el('input', { type: 'checkbox', id: 'gs' + i, checked: done.includes(i) });
    const label = el('label', { htmlFor: 'gs' + i }, (i + 1) + '. ' + s.title);
    if (s.time) label.append(' ', el('span', { className: 'time', textContent: '(' + s.time + ')' }));
    li.append(el('div', { className: 'top' }, box, label), el('p', { className: 'task', textContent: s.task }));
    const go = el('button', { type: 'button', textContent: 'Go to stage' });
    go.onclick = () => {
      const z = sections[s.section]; if (!z) return;
      const board = document.getElementById('board');
      board.scrollTo({ left: Math.max(0, z.x * scale - 24), top: Math.max(0, z.y * scale - 24), behavior: 'smooth' });
    };
    li.append(el('div', { className: 'acts' }, go));
    const d = el('details', {}, el('summary', { textContent: 'Stuck?' }), el('ul', {}, ...s.stuck.map(t => el('li', { textContent: t }))));
    li.append(d);
    box.onchange = () => {
      done = box.checked ? [...new Set([...done, i])] : done.filter(n => n !== i);
      try { localStorage.setItem(DONE, JSON.stringify(done)); } catch {}
      show();
    };
    list.append(li);
    return { li, box };
  });
  body.append(list);
  body.append(el('div', { className: 'general' }, el('h3', { textContent: data.general.title }), el('ul', {}, ...data.general.items.map(t => el('li', { textContent: t })))));
  function show() {
    items.forEach((it, i) => { it.li.classList.toggle('done', done.includes(i)); });
    progress.textContent = done.length + ' of ' + data.steps.length + ' stages done';
  }
  show();

  function place() { panel.style.top = root.classList.contains('side') ? '0' : header.offsetHeight + 'px'; }
  new ResizeObserver(place).observe(header);
  new MutationObserver(place).observe(root, { attributes: true, attributeFilter: ['class'] });
  place();

  function setOpen(open, remember = true) {
    root.classList.toggle('guide-open', open);
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? 'Hide guide' : 'Guide';
    if (remember) try { localStorage.setItem(OPEN, open ? 'yes' : 'no'); } catch {}
  }
  let saved = null;
  try { saved = localStorage.getItem(OPEN); } catch {}
  setOpen(saved ? saved === 'yes' : innerWidth >= 900, false);
  btn.onclick = () => setOpen(!root.classList.contains('guide-open'));
  document.getElementById('guideClose').onclick = () => { setOpen(false); btn.focus(); };
  panel.addEventListener('keydown', e => { if (e.key === 'Escape') { setOpen(false); btn.focus(); } });
});
</script>
'''


def inject(html):
    marker = '<script type="application/json" id="starter">'
    assert html.count(marker) == 1
    html = html.replace('</style>', CSS + '</style>', 1)
    brand = '<div class="brand"><i aria-hidden="true"></i>Sticky Notes</div>\n  '
    assert html.count(brand) == 1
    html = html.replace(brand, brand + BUTTON, 1)
    aside = ASIDE.replace('__DATA__', json.dumps(GUIDE).replace('<', '\\u003c'))
    return html.replace(marker, aside + marker, 1)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python3 add_guide.py activity.html index.html')
    page = open(sys.argv[1], encoding='utf-8').read()
    if 'id="guide-data"' in page:
        # Already has a guide panel: swap in the wording from guide.json
        import re
        data = json.dumps(GUIDE).replace('<', '\\u003c')
        page, n = re.subn(r'(<script type="application/json" id="guide-data">).*?(</script>)',
                          lambda m: m.group(1) + data + m.group(2), page, count=1, flags=re.S)
        assert n == 1
        out = page
    else:
        out = inject(page)
    open(sys.argv[2], 'w', encoding='utf-8').write(out)
    print('Written', sys.argv[2])
