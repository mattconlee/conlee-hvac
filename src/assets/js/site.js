/* Conlee HVAC: site behaviour. No dependencies. */
(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const RM = matchMedia('(prefers-reduced-motion: reduce)');
const smooth = () => (RM.matches ? 'auto' : 'smooth');
const ss = {
  get(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
  set(k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* storage unavailable */ } },
  del(k) { try { sessionStorage.removeItem(k); } catch (e) { /* storage unavailable */ } }
};
const pad = n => String(n).padStart(2, '0');
const ymd = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
const money = n => '$' + Math.round(n).toLocaleString('en-US');
const money2 = n => '$' + n.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const ROOT = (document.body.dataset.root || '');
const pmt = (P, apr, n) => { const r = apr / 1200; return r ? P * r / (1 - Math.pow(1 + r, -n)) : P / n; };

/* ---------- concept-site notice ---------- */
const demo = $('.demo');
if (demo) {
  if (ss.get('ch-demo') === '0') demo.remove();
  else $('button', demo)?.addEventListener('click', () => { demo.remove(); ss.set('ch-demo', '0'); });
}

/* ---------- header ---------- */
const hdr = $('.hdr');
if (hdr) {
  const onScroll = () => hdr.classList.toggle('is-stuck', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const toggles = $$('.nav [aria-controls]', hdr);
  let cur = null, timer = 0;
  const panel = b => document.getElementById(b.getAttribute('aria-controls'));
  const close = focus => {
    if (!cur) return;
    panel(cur).classList.remove('is-open'); cur.setAttribute('aria-expanded', 'false');
    if (focus) cur.focus();
    cur = null;
  };
  const open = b => {
    if (cur === b) return;
    close(); panel(b).classList.add('is-open'); b.setAttribute('aria-expanded', 'true'); cur = b;
  };
  toggles.forEach(b => {
    b.addEventListener('click', () => (cur === b ? close() : open(b)));
    b.parentElement.addEventListener('pointerenter', e => {
      if (e.pointerType !== 'mouse') return;
      clearTimeout(timer); timer = setTimeout(() => open(b), cur ? 0 : 110);
    });
  });
  $$('.nav > ul > li', hdr).forEach(li => li.addEventListener('pointerenter', e => {
    if (e.pointerType === 'mouse' && !li.querySelector('[aria-controls]')) { clearTimeout(timer); timer = setTimeout(() => close(), 120); }
  }));
  hdr.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') { clearTimeout(timer); timer = setTimeout(() => close(), 220); } });
  hdr.addEventListener('pointerenter', () => clearTimeout(timer));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && cur) close(true); });
  document.addEventListener('click', e => { if (cur && !hdr.contains(e.target)) close(); });
  hdr.addEventListener('focusout', e => { if (cur && !hdr.contains(e.relatedTarget)) close(); });
}

/* ---------- mobile menu ---------- */
const mnav = $('#mnav');
if (mnav) {
  const burger = $('.burger');
  burger?.addEventListener('click', () => {
    if (typeof mnav.showModal === 'function') mnav.showModal(); else mnav.setAttribute('open', '');
    burger.setAttribute('aria-expanded', 'true');
    document.documentElement.style.overflow = 'hidden';
  });
  const shut = () => { if (typeof mnav.close === 'function') mnav.close(); else { mnav.removeAttribute('open'); mnav.dispatchEvent(new Event('close')); } };
  mnav.addEventListener('close', () => {
    burger?.setAttribute('aria-expanded', 'false');
    document.documentElement.style.overflow = '';
  });
  mnav.addEventListener('click', e => { if (e.target === mnav) shut(); });
  $('.mnav-x', mnav)?.addEventListener('click', shut);
  $$('a', mnav).forEach(a => a.addEventListener('click', () => { if (a.hash && a.pathname === location.pathname) shut(); }));
  addEventListener('resize', () => { if (innerWidth > 1020 && mnav.open) shut(); });
}

/* ---------- service area: ZIP lookup ---------- */
const ZC = {};
const put = (city, list) => list.split(' ').forEach(z => { ZC[z] = city; });
put('Addison', '75001'); put('Allen', '75002 75013'); put('Carrollton', '75006 75007 75010'); put('Celina', '75009');
put('Coppell', '75019'); put('Flower Mound', '75022 75028'); put('Plano', '75023 75024 75025 75074 75075 75093 75094');
put('Frisco', '75033 75034 75035 75036'); put('Little Elm', '75068'); put('Irving', '75038 75039 75060 75061 75062 75063');
put('Garland', '75040 75041 75042 75043 75044'); put('Sachse', '75048'); put('Grand Prairie', '75050 75051 75052 75054');
put('The Colony', '75056'); put('Lewisville', '75057 75067 75077'); put('McKinney', '75069 75070 75071 75072');
put('Prosper', '75078'); put('Richardson', '75080 75081 75082'); put('Rockwall', '75032 75087'); put('Rowlett', '75088 75089');
put('Wylie', '75098'); put('Cedar Hill', '75104'); put('DeSoto', '75115'); put('Duncanville', '75116'); put('Lancaster', '75134');
put('Mesquite', '75149 75150 75181'); put('Balch Springs', '75180'); put('Forney', '75126'); put('Murphy', '75094');
put('Bedford', '76021 76022'); put('Colleyville', '76034'); put('Euless', '76039 76040'); put('Grapevine', '76051');
put('Hurst', '76053 76054'); put('Mansfield', '76063'); put('Southlake', '76092'); put('Keller', '76244 76248');
put('Burleson', '76028'); put('North Richland Hills', '76180 76182'); put('Haltom City', '76117'); put('Trophy Club', '76262');
put('Denton', '76201 76205 76207 76208 76209 76210'); put('Argyle', '76226'); put('Anna', '75409'); put('Melissa', '75454');
put('Princeton', '75407'); put('Waxahachie', '75165'); put('Midlothian', '76065'); put('Weatherford', '76086 76087 76088');
const EDGE = new Set('75090 75092 75020 75021 75165 76065 76086 76087 76088 75407 75126 76201 76205 76207 76208 76209 76210'.split(' '));
const NORTH = new Set(['Frisco', 'Plano', 'McKinney', 'Allen', 'Prosper', 'Celina', 'Little Elm', 'The Colony', 'Lewisville', 'Flower Mound', 'Denton', 'Anna', 'Melissa', 'Princeton', 'Argyle', 'Trophy Club']);
const WEST = new Set(['Fort Worth', 'Arlington', 'Mansfield', 'Burleson', 'Keller', 'Southlake', 'Grapevine', 'Colleyville', 'Euless', 'Bedford', 'Hurst', 'North Richland Hills', 'Haltom City', 'Weatherford', 'Midlothian', 'Grand Prairie']);
const zipInfo = z => {
  if (!/^\d{5}$/.test(z)) return null;
  let city = ZC[z];
  if (!city) {
    if (/^75[23]/.test(z)) city = 'Dallas';
    else if (/^761/.test(z)) city = 'Fort Worth';
    else if (/^760(0\d|1[0-9])$/.test(z)) city = 'Arlington';
  }
  const near = /^7(5[0-4]|6[0-2])/.test(z);
  if (!near) return { ok: false, out: true, txt: 'That ZIP is outside our North Texas service area.' };
  const edge = EDGE.has(z) || (!city && /^7(51|54|62)/.test(z));
  const place = city || 'Your area';
  const ctr = NORTH.has(place) ? 'Frisco' : (WEST.has(place) || /^76/.test(z)) ? 'Fort Worth' : 'Garland';
  if (edge) return { ok: true, edge: true, city: place, ctr, txt: place + ' is at the edge of our area. Book and we will confirm by phone.' };
  return { ok: true, city: place, ctr, txt: (city ? city : 'You are in our area') + (city ? ': served from our ' + ctr + ' service center.' : '. Served from our ' + ctr + ' service center.') };
};
const zipSay = (out, z) => {
  if (!out) return;
  const i = zipInfo(z);
  out.replaceChildren();
  if (!i) { out.className = out.className.replace(/\s?(ok|no)\b/g, ''); return; }
  out.classList.toggle('ok', i.ok && !i.edge); out.classList.toggle('no', !i.ok || !!i.edge);
  out.append(document.createTextNode((i.ok && !i.edge ? '✓ ' : '') + i.txt));
};
$$('[data-zip]').forEach(inp => {
  const out = document.getElementById(inp.dataset.zip);
  const run = () => { inp.value = inp.value.replace(/\D/g, '').slice(0, 5); zipSay(out, inp.value); };
  inp.addEventListener('input', run); run();
});
$$('form[data-zipcheck]').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault();
  const inp = $('input', f), out = $('.zip-msg', f) || $('.zip-msg', f.parentElement);
  inp.value = inp.value.replace(/\D/g, '').slice(0, 5);
  if (inp.value.length < 5) { out.className = 'zip-msg no'; out.textContent = 'Enter a 5-digit ZIP code.'; inp.focus(); return; }
  zipSay(out, inp.value);
}));

/* ---------- arrival windows (shared by the hero and the booking wizard) ---------- */
const WINS = [['8–11 am', 'Morning', 8], ['11 am–2 pm', 'Midday', 11], ['2–5 pm', 'Afternoon', 14], ['5–8 pm', 'Evening', 17]];
const DN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const hsh = s => { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) % 9973; return h; };
const NOW = new Date();
const dayAt = k => new Date(NOW.getFullYear(), NOW.getMonth(), NOW.getDate() + k);
const avail = (k, w) => {
  const d = dayAt(k), wi = WINS[w];
  if (d.getDay() === 0 && (w === 0 || w === 3)) return false;
  if (k === 0 && NOW.getHours() >= wi[2] - 1) return false;
  return hsh(ymd(d) + wi[0]) % 5 !== 0;
};
const techs = (k, w) => 1 + hsh(ymd(dayAt(k)) + w) % 4;
const dayName = k => (k === 0 ? 'Today' : k === 1 ? 'Tomorrow' : DN[dayAt(k).getDay()]);
const dayLong = k => dayAt(k).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' });
const dayShort = k => DN[dayAt(k).getDay()] + ' ' + MN[dayAt(k).getMonth()] + ' ' + dayAt(k).getDate();
const firstSlots = n => { const out = []; for (let k = 0; k < 14 && out.length < n; k++) for (let w = 0; w < WINS.length && out.length < n; w++) if (avail(k, w)) out.push([k, w]); return out; };

/* ---------- hero: home / business switch + three-tap request ---------- */
const ISSUES = {
  home: [['cool', 'No cooling', 'snowflake'], ['heat', 'No heat', 'flame'], ['leak', 'Water leak', 'droplets'], ['noise', 'Noise or smell', 'triangle-alert'], ['tuneup', 'Tune-up', 'wrench'], ['replace', 'New system quote', 'house-plus']],
  biz: [['down', 'Unit down', 'power'], ['temp', 'Space too hot or cold', 'thermometer'], ['refrig', 'Walk-in or refrigeration', 'refrigerator'], ['bas', 'Controls alarm', 'cpu'], ['pm', 'Maintenance agreement', 'clipboard-check'], ['project', 'Replacement or project', 'hard-hat']]
};
const URG = [['p1', 'Emergency', 'On site within 2 hours'], ['p2', 'Today', 'Same-day dispatch'], ['p3', 'Next business day', 'Scheduled visit'], ['plan', 'Planning', 'Quote, survey or PM']];
const svg = (id, cls = 'ico') => `<svg class="${cls}" aria-hidden="true"><use href="#i-${id}"/></svg>`;

$$('[data-req]').forEach(card => {
  const hero = card.closest('[data-hero]');
  let mode = card.dataset.req;
  const issues = $('[data-issues]', card), when = $('[data-when]', card), whenL = $('[data-when-l]', card);
  const zip = $('input[name=zip]', card), zout = $('.zip-msg', card), go = $('form', card), title = $('[data-req-title]', card);
  const draw = () => {
    issues.replaceChildren();
    ISSUES[mode].forEach(([v, t, ic], j) => {
      const l = el('label', 'chip' + (v === 'down' ? ' hot' : ''));
      l.innerHTML = `<input type="radio" name="issue" value="${v}"${j === 0 ? ' required' : ''}><span>${svg(ic)}${t}</span>`;
      issues.append(l);
    });
    when.replaceChildren();
    if (mode === 'home') {
      firstSlots(4).forEach(([k, w], j) => {
        const l = el('label', 'chip');
        l.innerHTML = `<input type="radio" name="slot" value="${k}-${w}"${j === 0 ? ' required' : ''}><span>${dayName(k)}, ${WINS[w][0]}</span>`;
        when.append(l);
      });
      whenL.textContent = 'Pick an arrival window';
    } else {
      URG.forEach(([v, t], j) => {
        const l = el('label', 'chip' + (v === 'p1' ? ' hot' : ''));
        l.innerHTML = `<input type="radio" name="slot" value="${v}"${j === 0 ? ' required' : ''}><span>${t}</span>`;
        when.append(l);
      });
      whenL.textContent = 'How soon do you need us?';
    }
    if (title) title.textContent = mode === 'home' ? 'Book a technician' : 'Request commercial service';
    $$('.req-step', card).forEach(s => s.classList.remove('is-done'));
    $('[data-req-go]', card).firstChild.textContent = mode === 'home' ? 'See times & finish booking ' : 'Continue to service request ';
    $$('[data-req-foot]', card).forEach(f => { f.hidden = f.dataset.reqFoot !== mode; });
  };
  const setMode = m => {
    mode = m;
    $$('.seg', card).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === m)));
    if (hero) {
      $$('[data-for]', hero).forEach(x => { x.hidden = x.dataset.for !== m; });
      $$('[data-bg]', hero).forEach(x => x.classList.toggle('is-on', x.dataset.bg === m));
    }
    draw(); ss.set('ch-mode', m);
  };
  $$('.seg', card).forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));
  card.addEventListener('change', e => {
    const s = e.target.closest('.req-step'); if (s && e.target.type === 'radio') s.classList.add('is-done');
  });
  zip.addEventListener('input', () => {
    zip.value = zip.value.replace(/\D/g, '').slice(0, 5);
    zipSay(zout, zip.value);
    zip.closest('.req-step').classList.toggle('is-done', !!zipInfo(zip.value)?.ok);
  });
  go.addEventListener('submit', e => {
    e.preventDefault();
    const iss = $('input[name=issue]:checked', card), sl = $('input[name=slot]:checked', card);
    const fail = (step, txt) => {
      zout.className = 'zip-msg no'; zout.textContent = txt;
      const f = $('input', step); f?.focus({ preventScroll: true }); step.scrollIntoView({ block: 'center', behavior: smooth() });
    };
    const steps = $$('.req-step', card);
    if (!iss) return fail(steps[0], mode === 'home' ? 'Choose what’s going on first.' : 'Choose the type of call first.');
    const zi = zipInfo(zip.value);
    if (!zi) return fail(steps[1], 'Enter a 5-digit ZIP code.');
    if (!zi.ok) return fail(steps[1], zi.txt + ' Call us and we’ll refer you to someone good.');
    if (!sl) return fail(steps[2], mode === 'home' ? 'Pick an arrival window.' : 'Choose how soon you need us.');
    ss.set('ch-req', JSON.stringify({ mode, issue: iss.value, zip: zip.value, slot: sl.value }));
    location.href = ROOT + (mode === 'home' ? 'residential/book.html#' : 'commercial/request.html#') + iss.value;
  });
  const start = hero && hero.dataset.hero === 'switch' ? (ss.get('ch-mode') || mode) : mode;
  setMode(start === 'biz' ? 'biz' : 'home');
});

/* ---------- section nav highlight ---------- */
$$('.subnav').forEach(nav => {
  const links = $$('a[href^="#"]', nav);
  const secs = links.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
  if (!secs.length) return;
  let q = 0;
  const pick = () => {
    q = 0;
    const y = (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hdr')) || 74) + 90;
    let on = secs[0];
    secs.forEach(s => { if (s.getBoundingClientRect().top <= y) on = s; });
    links.forEach(a => {
      const hit = a.hash.slice(1) === on.id;
      a.classList.toggle('is-on', hit);
      if (hit) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
      const sc = a.parentElement;
      if (hit && sc.scrollWidth > sc.clientWidth) sc.scrollTo({ left: a.offsetLeft - sc.offsetLeft - 16, behavior: smooth() });
    });
  };
  addEventListener('scroll', () => { if (!q) q = requestAnimationFrame(pick); }, { passive: true });
  addEventListener('resize', pick);
  pick();
});

/* ---------- tabs ---------- */
$$('[role=tablist]').forEach(tl => {
  const tabs = $$('[role=tab]', tl);
  const sel = (t, focus) => {
    tabs.forEach(x => {
      const on = x === t;
      x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      const p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
    });
    if (focus) t.focus();
  };
  tabs.forEach((t, k) => {
    t.addEventListener('click', () => sel(t));
    t.addEventListener('keydown', e => {
      const v = tl.getAttribute('aria-orientation') === 'vertical';
      const n = { ArrowRight: v ? 0 : 1, ArrowLeft: v ? 0 : -1, ArrowDown: v ? 1 : 0, ArrowUp: v ? -1 : 0 }[e.key];
      if (n) { e.preventDefault(); sel(tabs[(k + n + tabs.length) % tabs.length], true); }
      if (e.key === 'Home') { e.preventDefault(); sel(tabs[0], true); }
      if (e.key === 'End') { e.preventDefault(); sel(tabs[tabs.length - 1], true); }
    });
  });
  const pre = location.hash && tabs.find(t => t.dataset.hash === location.hash.slice(1));
  sel(pre || tabs.find(t => t.getAttribute('aria-selected') === 'true') || tabs[0]);
  addEventListener('hashchange', () => { const h = tabs.find(t => t.dataset.hash === location.hash.slice(1)); if (h) sel(h); });
});

/* ---------- filters (reviews, projects) ---------- */
$$('[data-filter]').forEach(f => {
  const items = $$(f.dataset.filter), btns = $$('button', f), out = document.getElementById(f.dataset.count || '');
  const run = v => {
    let n = 0;
    items.forEach(it => { const hit = v === 'all' || (it.dataset.cat || '').split(' ').includes(v); it.hidden = !hit; if (hit) n++; });
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === v)));
    if (out) out.textContent = n + (n === 1 ? ' shown' : ' shown');
  };
  btns.forEach(b => b.addEventListener('click', () => run(b.dataset.v)));
  run('all');
});

/* ---------- price guide search ---------- */
$$('[data-search]').forEach(inp => {
  const tbl = document.getElementById(inp.dataset.search), none = document.getElementById(inp.dataset.none || '');
  const rows = $$('tbody tr', tbl);
  inp.addEventListener('input', () => {
    const q = inp.value.trim().toLowerCase();
    let grp = null, grpHit = false, any = 0;
    const flush = () => { if (grp) grp.hidden = !grpHit; };
    rows.forEach(r => {
      if (r.classList.contains('grp')) { flush(); grp = r; grpHit = false; return; }
      const hit = !q || r.textContent.toLowerCase().includes(q) || (grp && grp.textContent.toLowerCase().includes(q));
      r.hidden = !hit; if (hit) { grpHit = true; any++; }
    });
    flush();
    if (none) none.hidden = any > 0;
  });
});

/* ---------- toggles that swap content (monthly/annual, cool/heat) ---------- */
$$('[data-toggle]').forEach(g => {
  const btns = $$('button', g), scope = document.getElementById(g.dataset.toggle) || document;
  const set = v => {
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === v)));
    if (scope.dataset) scope.dataset.mode = v;
    $$('[data-vis]', scope).forEach(x => { x.hidden = x.dataset.vis !== v; });
    scope.dispatchEvent(new CustomEvent('modechange', { detail: v }));
  };
  btns.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
  set((btns.find(b => b.getAttribute('aria-pressed') === 'true') || btns[0]).dataset.v);
});

/* ---------- diagrams: hotspots ---------- */
$$('.dgm').forEach(d => {
  const note = $('.dgm-note', d), hots = $$('.hot', d), base = note ? note.innerHTML : '';
  const show = h => {
    hots.forEach(x => x.classList.toggle('is-on', x === h));
    if (!note) return;
    const k = d.dataset.mode && h.dataset[d.dataset.mode] ? h.dataset[d.dataset.mode] : h.dataset.note;
    note.replaceChildren();
    const b = el('b', '', h.getAttribute('aria-label')); note.append(b, document.createTextNode(' ' + k));
  };
  hots.forEach(h => {
    h.addEventListener('click', () => show(h));
    h.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(h); } });
  });
  d.addEventListener('modechange', () => { const on = hots.find(h => h.classList.contains('is-on')); if (on) show(on); else if (note) note.innerHTML = base; });
});

/* wide drawings: start centered on phones and say they scroll */
$$('.dgm-scroll').forEach(sc => {
  const fit = () => {
    const over = sc.scrollWidth - sc.clientWidth;
    let hint = sc.nextElementSibling?.classList.contains('swipe') ? sc.nextElementSibling : null;
    if (over > 8) {
      if (!sc.dataset.c) { sc.scrollLeft = over / 2; sc.dataset.c = '1'; }
      if (!hint) { hint = el('p', 'swipe', 'Swipe sideways to see the whole drawing.'); sc.after(hint); }
    } else if (hint) hint.remove();
  };
  fit(); addEventListener('resize', fit);
});

/* ---------- forms ---------- */
const MAXF = 8 * 1024 * 1024, MAXT = 25 * 1024 * 1024, MAXN = 6;
const kb = b => (b > 1048576 ? (b / 1048576).toFixed(1) + ' MB' : Math.ceil(b / 1024) + ' KB');
const fldOf = x => x.closest('.field') || x.closest('fieldset') || x.closest('.check');
const msgFor = x => {
  const v = x.validity;
  if (x.dataset.msg && !v.valid) return x.dataset.msg;
  if (v.valueMissing) return x.type === 'checkbox' ? 'Please tick this box.' : x.type === 'radio' ? 'Choose one.' : x.tagName === 'SELECT' ? 'Choose an option.' : 'This is required.';
  if (v.typeMismatch && x.type === 'email') return 'Enter an email address like name@example.com.';
  if (v.patternMismatch) return x.title || 'Check the format.';
  if (v.tooShort) return 'A little more detail, please.';
  if (v.rangeUnderflow || v.rangeOverflow) return x.title || x.validationMessage;
  return x.validationMessage;
};
const mark = (x, bad, txt) => {
  const f = fldOf(x); if (!f) return;
  f.classList.toggle('is-bad', bad);
  let e = $(':scope > .err', f) || $('.err', f);
  if (!e) { e = el('p', 'err'); e.id = (x.id || x.name) + '-err'; f.append(e); }
  if (!e.id) e.id = (x.id || x.name) + '-err';
  e.textContent = bad ? txt : '';
  if (bad) { x.setAttribute('aria-invalid', 'true'); x.setAttribute('aria-describedby', e.id); } else x.removeAttribute('aria-invalid');
};
const checkGroup = fs => {
  const ok = $$('input[type=checkbox]', fs).some(b => b.checked);
  fs.classList.toggle('is-bad', !ok);
  let e = $('.err', fs);
  if (!e) { e = el('p', 'err'); fs.append(e); }
  e.textContent = ok ? '' : (fs.dataset.msg || 'Choose at least one.');
  return ok;
};
const telCheck = x => {
  if (x.type !== 'tel') return;
  const d = x.value.replace(/\D/g, '');
  x.setCustomValidity(!x.value || d.length === 10 || (d.length === 11 && d[0] === '1') ? '' : 'Enter a 10-digit phone number.');
};
const validate = scope => {
  let first = null;
  const seen = new Set();
  $$('input,select,textarea', scope).forEach(x => {
    if (x.type === 'hidden' || x.disabled || x.closest('.hp') || x.closest('[hidden]')) return;
    if (x.type === 'radio') { if (seen.has(x.name)) return; seen.add(x.name); }
    telCheck(x);
    const ok = x.checkValidity();
    mark(x, !ok, ok ? '' : (x.type === 'tel' && x.validationMessage) || msgFor(x));
    if (!ok && !first) first = x;
  });
  $$('fieldset[data-req-group]', scope).forEach(fs => { if (fs.closest('[hidden]')) return; if (!checkGroup(fs) && !first) first = $('input', fs); });
  $$('.drop', scope).forEach(d => { if (d.classList.contains('is-bad') && !first) first = $('input', d); });
  if (first) { first.focus({ preventScroll: true }); (fldOf(first) || first).scrollIntoView({ block: 'center', behavior: smooth() }); }
  return !first;
};

$$('form[data-form]').forEach(form => {
  const t = $('input[name=_t]', form); let t0 = Date.now();
  $$('input,select,textarea', form).forEach(x => {
    const ev = x.type === 'checkbox' || x.type === 'radio' || x.tagName === 'SELECT' ? 'change' : 'blur';
    x.addEventListener(ev, () => {
      const f = fldOf(x);
      if (f && f.classList.contains('is-bad')) {
        if (f.matches('fieldset[data-req-group]')) checkGroup(f);
        else { telCheck(x); const ok = x.checkValidity(); mark(x, !ok, ok ? '' : (x.type === 'tel' && x.validationMessage) || msgFor(x)); }
      }
    });
    if (ev === 'blur') x.addEventListener('input', () => {
      const f = fldOf(x);
      if (!f || !f.classList.contains('is-bad') || f.matches('fieldset')) return;
      telCheck(x);
      if (x.checkValidity()) mark(x, false, '');
    });
  });

  /* file drop: photos of the unit, nameplates, drawings */
  $$('.drop', form).forEach(d => {
    const inp = $('input[type=file]', d), list = $('.files', d), err = $('.err', d.parentElement);
    const okType = f => /\.(pdf|jpe?g|png|heic|heif|webp|docx?)$/i.test(f.name);
    const show = () => {
      const fs = Array.from(inp.files || []); list.replaceChildren();
      let bad = '', tot = 0;
      fs.forEach(f => {
        tot += f.size;
        const li = el('li'); li.append(el('span', '', f.name), el('span', 'muted', ' ' + kb(f.size))); list.append(li);
        if (!okType(f)) bad = f.name + ' is not a photo, PDF or Word file.';
        else if (f.size > MAXF) bad = f.name + ' is over 8 MB.';
      });
      if (!bad && fs.length > MAXN) bad = 'Up to ' + MAXN + ' files, please.';
      if (!bad && tot > MAXT) bad = 'Files total ' + kb(tot) + '; the limit is 25 MB.';
      d.classList.toggle('is-bad', !!bad);
      d.parentElement.classList.toggle('is-bad', !!bad);
      if (err) err.textContent = bad;
    };
    inp.addEventListener('change', show);
    ['dragenter', 'dragover'].forEach(n => d.addEventListener(n, () => d.classList.add('is-over')));
    ['dragleave', 'drop'].forEach(n => d.addEventListener(n, () => d.classList.remove('is-over')));
  });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (form.dataset.wiz !== undefined && !form.classList.contains('at-end')) return;
    if (!validate(form)) return;
    const btn = $('button[type=submit]', form), msg = $('.form-msg', form) || $('.form-msg', form.parentElement);
    const label = btn ? btn.innerHTML : '';
    if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
    const say = (cls, head, txt) => {
      if (!msg) return;
      msg.className = 'form-msg ' + cls; msg.replaceChildren();
      msg.append(el('strong', '', head), document.createTextNode(txt));
      msg.setAttribute('tabindex', '-1'); msg.focus({ preventScroll: true });
      msg.scrollIntoView({ block: 'center', behavior: smooth() });
    };
    if (t) t.value = String(Math.round((Date.now() - t0) / 1000));
    let data = null;
    try {
      const res = await fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      data = await res.json();
    } catch (err) { data = null; }
    if (btn) { btn.disabled = false; btn.innerHTML = label; }
    if (data && data.ok && !data.demo) {
      say('ok', form.dataset.okHead || 'Thank you. Your request is in.', ' ' + (form.dataset.ok || 'We’ll be in touch within one business day.'));
      form.reset(); form.classList.add('is-sent'); ss.del('ch-req');
      t0 = Date.now();
    } else if (data && data.ok && data.demo) {
      say('info', 'The form works, but this copy has no inbox set.', ' The handler checked your entries and attachments, then stopped because no recipient address is configured on this server. Nothing was delivered.');
    } else if (data && data.error) {
      say('bad', 'That didn’t go through.', ' ' + data.error);
    } else {
      say('info', 'Preview copy: nothing was sent.', ' Your entries passed every check. On the live site this form posts to a secure PHP handler on the host, which runs only once the site is deployed.');
    }
  });
});

/* ---------- booking wizard ---------- */
$$('form[data-wiz]').forEach(form => {
  const panes = $$('.wiz-pane', form), steps = $$('.wiz-steps li', form);
  const back = $('[data-back]', form), next = $('[data-next]', form), sub = $('button[type=submit]', form);
  const sum = $('.wiz-sum', form.closest('.wiz-wrap') || document);
  let k = 0;
  const go = (n, init) => {
    k = n;
    panes.forEach((p, j) => { p.hidden = j !== k; });
    steps.forEach((s, j) => { s.classList.toggle('is-on', j === k); s.classList.toggle('is-done', j < k); if (j === k) s.setAttribute('aria-current', 'step'); else s.removeAttribute('aria-current'); });
    back.hidden = k === 0; next.hidden = k === panes.length - 1; sub.hidden = k !== panes.length - 1;
    form.classList.toggle('at-end', k === panes.length - 1);
    if (k === panes.length - 1) review();
    if (init) return;
    const h = $('h2', panes[k]); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    form.scrollIntoView({ block: 'start', behavior: smooth() });
  };
  const stepOk = () => validate(panes[k]);
  form.addEventListener('submit', () => { if (k < panes.length - 1 && stepOk()) go(k + 1); });
  next.addEventListener('click', () => { if (stepOk()) go(k + 1); });
  back.addEventListener('click', () => go(k - 1));
  $$('[data-goto]', form).forEach(b => b.addEventListener('click', () => go(+b.dataset.goto)));

  /* days and arrival windows */
  const days = $('[data-days]', form), wins = $('[data-wins]', form);
  let selK = null;
  const drawWins = () => {
    if (!wins) return;
    wins.replaceChildren();
    const h = el('p', 'day-h', dayLong(selK)); wins.append(h);
    WINS.forEach((w, j) => {
      const ok = avail(selK, j);
      const l = el('label', 'win');
      const inp = el('input'); inp.type = 'radio'; inp.name = 'window'; inp.value = dayShort(selK) + ', ' + w[0]; inp.disabled = !ok; inp.dataset.k = selK + '-' + j;
      if (j === 0) { inp.required = true; inp.dataset.msg = 'Choose an arrival window.'; }
      const s = el('span'); s.append(el('b', '', w[0]), el('small', '', w[1] + ' arrival'), el('em', '', ok ? (techs(selK, j) === 1 ? '1 opening left' : techs(selK, j) + ' openings') : 'Booked'));
      l.append(inp, s); wins.append(l);
    });
  };
  if (days) {
    for (let j = 0; j < 14; j++) {
      const open = WINS.some((w, i) => avail(j, i));
      const l = el('label', 'day');
      const inp = el('input'); inp.type = 'radio'; inp.name = 'date'; inp.value = ymd(dayAt(j)); inp.disabled = !open; inp.dataset.k = j;
      inp.setAttribute('aria-label', (j === 0 ? 'Today, ' : j === 1 ? 'Tomorrow, ' : '') + dayLong(j) + (open ? '' : ', no openings'));
      const s = el('span'); s.append(el('small', '', j === 0 ? 'Today' : j === 1 ? 'Tmrw' : DN[dayAt(j).getDay()]), el('b', '', String(dayAt(j).getDate())), el('small', '', MN[dayAt(j).getMonth()]));
      l.append(inp, s); days.append(l);
      inp.addEventListener('change', () => { selK = j; drawWins(); summary(); });
    }
  }

  /* prefill from the hero request or a link */
  let pre = null;
  try { pre = JSON.parse(ss.get('ch-req') || 'null'); } catch (e) { pre = null; }
  const want = (location.hash || '').slice(1) || (pre && pre.issue);
  if (want) { const r = $(`input[name=issue][value="${CSS.escape(want)}"]`, form); if (r) r.checked = true; }
  const zipIn = $('input[name=zip]', form);
  if (pre && pre.zip && zipIn && !zipIn.value) { zipIn.value = pre.zip; zipIn.dispatchEvent(new Event('input')); }
  if (days) {
    let pk = null, pw = null;
    if (pre && pre.slot && /^\d+-\d+$/.test(pre.slot)) { [pk, pw] = pre.slot.split('-').map(Number); }
    const dIn = pk != null ? $(`input[name=date][data-k="${pk}"]:not(:disabled)`, days) : null;
    const first = dIn || $('input[name=date]:not(:disabled)', days);
    if (first) { first.checked = true; selK = +first.dataset.k; drawWins(); }
    if (pk != null && pk === selK) { const w = $(`input[name=window][data-k="${pk}-${pw}"]:not(:disabled)`, wins); if (w) w.checked = true; }
  }
  const pf = $('[data-prefilled]', form);
  if (pf && pre && pre.mode === 'home') pf.hidden = false;

  /* emergency nudge */
  const urgent = $('[data-urgent]', form);
  const nudge = () => {
    if (!urgent) return;
    const v = $('input[name=issue]:checked', form)?.value, at = $('input[name=risk]:checked', form)?.value;
    urgent.hidden = !(at === 'yes' || v === 'leak' && $('input[name=ceiling]:checked', form)?.value === 'yes');
  };

  const summary = () => {
    nudge();
    if (!sum) return;
    const iss = $('input[name=issue]:checked', form);
    $('[data-s=svc]', sum).textContent = iss ? iss.dataset.label : 'Not chosen yet';
    const w = $('input[name=window]:checked', form);
    $('[data-s=when]', sum).textContent = w ? w.value : selK != null ? dayShort(selK) + ', choose a window' : 'Not chosen yet';
    const z = zipIn && zipIn.value.trim(), zi = z ? zipInfo(z) : null;
    $('[data-s=where]', sum).textContent = zi && zi.ok ? (zi.city !== 'Your area' ? zi.city + ' ' : '') + z : 'Not entered yet';
    const fee = $('[data-s=fee]', sum);
    if (fee) {
      const club = $('input[name=member]:checked', form)?.value === 'yes';
      const v = iss ? iss.value : '';
      fee.textContent = v === 'replace' ? 'Free in-home estimate' : v === 'tuneup' ? (club ? 'Included in your plan' : '$129 tune-up') : club ? 'Waived for members' : '$89, waived with any repair';
    }
  };
  const review = () => {
    const out = $('[data-review]', form); if (!out) return;
    const fd = new FormData(form), rows = [];
    const iss = $('input[name=issue]:checked', form);
    rows.push(['Service', iss ? iss.dataset.label : '—']);
    rows.push(['System', [fd.get('system'), fd.get('age')].filter(Boolean).join(', ') || '—']);
    rows.push(['Arrival', fd.get('window') || '—']);
    rows.push(['Address', [fd.get('address'), fd.get('zip')].filter(Boolean).join(', ') || '—']);
    rows.push(['Contact', [fd.get('name'), fd.get('phone'), fd.get('email')].filter(Boolean).join(' · ') || '—']);
    out.replaceChildren();
    rows.forEach(([a, b]) => { const d = el('div'); d.append(el('dt', '', a), el('dd', '', b)); out.append(d); });
  };
  form.addEventListener('change', summary); form.addEventListener('input', summary);
  go(0, true); summary();
});

/* ---------- commercial request: prefill from the hero ---------- */
$$('form[data-creq]').forEach(form => {
  let pre = null;
  try { pre = JSON.parse(ss.get('ch-req') || 'null'); } catch (e) { pre = null; }
  const want = (location.hash || '').slice(1) || (pre && pre.mode === 'biz' && pre.issue);
  if (want) { const s = $('select[name=calltype]', form); if (s && $(`option[value="${CSS.escape(want)}"]`, s)) s.value = want; }
  if (pre && pre.mode === 'biz') {
    const z = $('input[name=zip]', form); if (z && !z.value) { z.value = pre.zip || ''; z.dispatchEvent(new Event('input')); }
    const p = $(`input[name=priority][value="${CSS.escape(pre.slot || '')}"]`, form); if (p) p.checked = true;
    const pf = $('[data-prefilled]', form); if (pf) pf.hidden = false;
  }
  const p1 = $('[data-p1]', form);
  const upd = () => { if (p1) p1.hidden = $('input[name=priority]:checked', form)?.value !== 'p1'; };
  form.addEventListener('change', upd); upd();
});

/* ---------- replacement estimator ---------- */
$$('[data-est]').forEach(box => {
  const f = n => $(`[name=${n}]`, box);
  const out = k => $(`[data-o=${k}]`, box);
  const TIER = {
    good: { name: 'Good', base: 8400, hi: 9800, ton: 900, seer: '14.3–15.2 SEER2', stage: 'Single-stage compressor', war: '10-year parts and labor' },
    better: { name: 'Better', base: 10900, hi: 12700, ton: 1100, seer: '16–17.5 SEER2', stage: 'Two-stage compressor, variable-speed blower', war: '10-year parts and labor' },
    best: { name: 'Best', base: 14600, hi: 17200, ton: 1350, seer: '19–22 SEER2', stage: 'Variable-speed inverter compressor', war: '12-year parts and labor' }
  };
  const SYS = { split: ['AC with gas furnace', 0], hp: ['Heat pump with air handler', 400], dual: ['Dual fuel: heat pump with gas furnace', 1900] };
  const calc = () => {
    const sq = +f('sqft').value, st = +$('[name=stories]:checked', box).value, era = $('[name=era]:checked', box).value;
    const sys = $('[name=sys]:checked', box).value, tier = TIER[$('[name=tier]:checked', box).value];
    out('sqft').textContent = sq.toLocaleString('en-US') + ' sq ft';
    const per = era === 'old' ? 500 : era === 'mid' ? 570 : 640;
    const two = st === 2 && sq >= 2600;
    const rnd = x => Math.min(5, Math.max(1.5, Math.round(x * 2) / 2));
    const tons = two ? [rnd(sq * 0.56 / per), rnd(sq * 0.44 / per)] : [rnd(sq / per)];
    const one = t => [tier.base + (t - 3) * tier.ton + SYS[sys][1], tier.hi + (t - 3) * tier.ton * 1.15 + SYS[sys][1] * 1.1];
    let lo = 0, hi = 0;
    tons.forEach(t => { const [a, b] = one(t); lo += a; hi += b; });
    if (two) { lo *= 0.95; hi *= 0.95; }
    lo = Math.round(lo / 100) * 100; hi = Math.round(hi / 100) * 100;
    out('tons').textContent = tons.map(t => t + '-ton').join(' + ') + (two ? ' (two systems)' : '');
    out('range').textContent = money(lo) + '–' + money(hi);
    out('mo').textContent = money(pmt(lo, 9.99, 120));
    out('zero').textContent = money(lo / 18);
    out('tier').textContent = tier.name + ': ' + SYS[sys][0];
    out('seer').textContent = tier.seer;
    out('stage').textContent = tier.stage;
    out('war').textContent = tier.war;
    ss.set('ch-est', JSON.stringify({ tons: tons.join('+'), tier: tier.name, sys: SYS[sys][0], range: money(lo) + '–' + money(hi) }));
  };
  box.addEventListener('input', calc); box.addEventListener('change', calc); calc();
});
/* carry an estimate into the estimate request form */
$$('[data-est-in]').forEach(inp => {
  let e = null; try { e = JSON.parse(ss.get('ch-est') || 'null'); } catch (x) { e = null; }
  if (e) inp.value = e.tier + ', ' + e.sys + ', ' + e.tons + ' ton, est. ' + e.range;
});

/* ---------- financing calculator ---------- */
$$('[data-fin]').forEach(box => {
  const amt = $('[name=amount]', box), plan = $('[name=plan]', box);
  const o = k => $(`[data-o=${k}]`, box);
  const calc = () => {
    const P = +amt.value, [apr, n, label] = plan.value.split('|');
    o('amount').textContent = money(P);
    const m = pmt(P, +apr, +n);
    o('mo').textContent = money(m);
    o('term').textContent = label;
    o('total').textContent = money(m * +n);
    o('int').textContent = money(Math.max(0, m * +n - P));
  };
  box.addEventListener('input', calc); box.addEventListener('change', calc); calc();
});

/* ---------- Comfort Club builder ---------- */
$$('[data-club]').forEach(box => {
  const P = { essential: 16.95, plus: 24.95, total: 39.95 }, ADD = { essential: 8, plus: 11, total: 19 };
  const o = k => $$(`[data-o=${k}]`, box);
  const calc = () => {
    const n = +$('[name=systems]', box).value, yr = box.dataset.mode === 'yr';
    $$('[data-plan]', box).forEach(c => {
      const p = c.dataset.plan, m = P[p] + ADD[p] * (n - 1);
      $('[data-price]', c).textContent = yr ? money(m * 11) : money2(m);
      $('[data-per]', c).textContent = yr ? '/year' : '/month';
    });
    o('n').forEach(x => { x.textContent = n + (n === 1 ? ' system' : ' systems'); });
  };
  box.addEventListener('input', calc); box.addEventListener('change', calc); box.addEventListener('modechange', calc); calc();
});

/* ---------- commercial PM agreement builder ---------- */
$$('[data-pm]').forEach(box => {
  const T = {
    rtu: ['Packaged rooftop unit', 'tons', 4, 95, 'Quarterly: filters, belts, coil check, economizer test; annual coil wash and refrigerant check'],
    split: ['Split system', 'tons', 2, 80, 'Semiannual: filters, coils, drains, refrigerant circuit and controls'],
    vrf: ['VRF outdoor unit', 'tons', 4, 120, 'Quarterly: error history, refrigerant check, coils; annual indoor unit and branch selector service'],
    ahu: ['Air handler', 'tons', 4, 90, 'Quarterly: filters, belts, bearings, coils, dampers, condensate'],
    chill_a: ['Air-cooled chiller', 'tons', 4, 22, 'Monthly logs; quarterly inspection; annual teardown inspection, oil analysis'],
    chill_w: ['Water-cooled chiller', 'tons', 4, 26, 'Monthly logs; annual tube cleaning, eddy-current every 3 years, oil and refrigerant analysis'],
    tower: ['Cooling tower', 'tons', 4, 12, 'Quarterly: basin, fill, drift eliminators, fan drive, water-treatment check'],
    boiler: ['Boiler', 'MBH', 2, 1.6, 'Semiannual: combustion analysis, safeties, low-water cutoff; annual inspection prep'],
    walkin: ['Walk-in cooler or freezer', 'boxes', 4, 260, 'Quarterly: coils, defrost, door gaskets and heaters, temperature logs'],
    ice: ['Ice machine', 'units', 4, 190, 'Quarterly: sanitize, descale, filter change'],
    crac: ['CRAC / CRAH unit', 'tons', 12, 70, 'Monthly: filters, humidifier, belts, alarm test; quarterly coil and refrigerant check'],
    mau: ['Kitchen make-up air or exhaust fan', 'units', 4, 210, 'Quarterly: belts, bearings, filters, burner check and interlock test']
  };
  const MIN = { rtu: 3, split: 1.5, vrf: 6, ahu: 5, chill_a: 80, chill_w: 150, tower: 150, boiler: 400, walkin: 1, ice: 1, crac: 10, mau: 1 };
  const lines = $('[data-lines]', box), tpl = $('template', box), add = $('[data-add]', box);
  const o = k => $(`[data-o=${k}]`, box);
  const newLine = (type = 'rtu', qty = 6, size = 10) => {
    const n = tpl.content.firstElementChild.cloneNode(true);
    const id = 'l' + Math.random().toString(36).slice(2, 7);
    $$('[data-id]', n).forEach(x => { x.id = id + x.dataset.id; });
    $$('label[data-for]', n).forEach(x => { x.htmlFor = id + x.dataset.for; });
    $('select', n).value = type; $('[name=qty]', n).value = qty; $('[name=size]', n).value = size;
    $('.x', n).addEventListener('click', () => { if ($$('.pm-line', lines).length > 1) { n.remove(); calc(); } });
    lines.append(n); unit(n);
  };
  const unit = n => { const t = T[$('select', n).value]; $('[data-unit]', n).textContent = 'Size (' + t[1] + ')'; };
  const calc = () => {
    const tier = $('[name=cover]:checked', box).value, M = { inspect: 1, priority: 1.22, full: 2.35 }[tier];
    let yr = 0, visits = 0, units = 0, tons = 0; const tasks = [];
    $$('.pm-line', lines).forEach(n => {
      const ty = $('select', n).value, t = T[ty];
      const q = Math.max(0, Math.min(500, +$('[name=qty]', n).value || 0)), s = Math.max(MIN[ty], +$('[name=size]', n).value || 0);
      const per = ty === 'boiler' ? 480 + s * t[3] * 0.4 : ty === 'walkin' || ty === 'ice' || ty === 'mau' ? t[3] * 4 : (ty.startsWith('chill') || ty === 'tower') ? 1800 + s * t[3] : 220 + s * t[3];
      yr += q * per; units += q; visits = Math.max(visits, ty.startsWith('chill') || ty === 'crac' ? 12 : t[2]);
      if (t[1] === 'tons') tons += q * s;
      if (q && !tasks.find(x => x[0] === t[0])) tasks.push([t[0], t[4]]);
    });
    yr *= M;
    const sites = Math.max(1, +$('[name=sites]', box).value || 1);
    if (sites > 1) yr *= 1 - Math.min(0.12, (sites - 1) * 0.015);
    o('yr').textContent = money(Math.round(yr / 10) * 10);
    o('mo').textContent = money(yr / 12);
    o('visits').textContent = visits + ' per year';
    o('units').textContent = units.toLocaleString('en-US') + (tons ? ' (' + Math.round(tons).toLocaleString('en-US') + ' tons)' : '');
    o('resp').textContent = tier === 'inspect' ? '4 hours, standard rates' : '2 hours, 24/7';
    o('repairs').textContent = tier === 'inspect' ? 'Time and materials' : tier === 'priority' ? '15% off labor and parts' : 'Parts and labor covered';
    const ul = o('tasks'); ul.replaceChildren();
    tasks.forEach(([a, b]) => { const li = el('li'); li.append(el('b', '', a + ': '), document.createTextNode(b)); ul.append(li); });
  };
  add.addEventListener('click', () => { newLine('split', 2, 4); calc(); $$('.pm-line select', lines).pop().focus(); });
  lines.addEventListener('change', e => { if (e.target.matches('select')) { const n = e.target.closest('.pm-line'); unit(n); const ty = e.target.value; $('[name=size]', n).value = { rtu: 10, split: 4, vrf: 20, ahu: 15, chill_a: 200, chill_w: 400, tower: 400, boiler: 2000, walkin: 1, ice: 1, crac: 30, mau: 1 }[ty]; } calc(); });
  box.addEventListener('input', calc); box.addEventListener('change', calc);
  newLine('rtu', 8, 10); newLine('walkin', 2, 1); calc();
  const send = $('[data-pm-send]', box);
  send?.addEventListener('click', () => {
    const rows = $$('.pm-line', lines).map(n => $('[name=qty]', n).value + ' × ' + T[$('select', n).value][0] + ' (' + $('[name=size]', n).value + ' ' + T[$('select', n).value][1] + ')');
    ss.set('ch-pm', rows.join('; ') + ' · ' + $('[name=cover]:checked', box).dataset.label + ' · est. ' + o('yr').textContent + '/yr');
  });
});
$$('[data-pm-in]').forEach(inp => { const v = ss.get('ch-pm'); if (v && !inp.value) inp.value = v; });

/* ---------- RTU fleet planner ---------- */
$$('[data-fleet]').forEach(box => {
  const f = n => $(`[name=${n}]`, box), o = k => $(`[data-o=${k}]`, box);
  const calc = () => {
    const n = +f('units').value, age = +f('age').value, ton = +f('tons').value, eer = +f('eer').value;
    o('units').textContent = n; o('age').textContent = age + ' yrs'; o('tons').textContent = ton + ' tons';
    const life = 15, past = Math.round(n * Math.max(0, Math.min(1, (age - life + 6) / 10)));
    const per = 3200 * ton + 6500;
    const yrs = [0, 0, 0, 0, 0];
    let left = n;
    for (let y = 0; y < 5; y++) { const due = Math.round(n * Math.max(0, Math.min(1, (age + y - life + 6) / 10))) - (n - left); const k = Math.max(0, Math.min(left, due)); yrs[y] = k; left -= k; }
    const bars = $('[data-o=bars]', box); bars.replaceChildren();
    const mx = Math.max(1, ...yrs);
    const y0 = NOW.getFullYear() + 1;
    yrs.forEach((k, y) => {
      const row = el('div', 'fl-row');
      const lab = el('span', 'fl-y', String(y0 + y)), bar = el('i', 'fl-b'), val = el('span', 'fl-v', k + ' units · ' + money(k * per));
      bar.style.setProperty('--w', (k / mx * 100).toFixed(1) + '%');
      row.append(lab, bar, val); bars.append(row);
    });
    o('past').textContent = past + ' of ' + n;
    o('capex').textContent = money(yrs.reduce((a, b) => a + b, 0) * per);
    const kwh = n * ton * 12 * 1650 / 1000 * (1 / eer - 1 / 14.8) * 1000 / 12 * 12;
    o('kwh').textContent = Math.max(0, Math.round(kwh / 1000) * 1000).toLocaleString('en-US') + ' kWh';
    o('usd').textContent = money(Math.max(0, kwh * 0.11));
  };
  box.addEventListener('input', calc); calc();
});

/* ---------- emergency triage ---------- */
$$('[data-triage]').forEach(box => {
  const out = $('[data-o=result]', box);
  const R = {
    gas: ['bad', 'Leave the house now.', 'Don’t flip switches or start a car in the garage. From outside, call 911 and Atmos Energy’s emergency line. Call us once the gas utility has made it safe; we’ll repair the furnace or gas line the same day.'],
    co: ['bad', 'Get everyone outside and call 911.', 'A sounding CO alarm is an emergency even if no one feels sick. Leave the furnace off. We can be there today to find the source and test every gas appliance.'],
    water: ['warn', 'Turn the system off at the thermostat, then call us now.', 'Put a towel or pan under the drip and, if water is coming through a ceiling, poke a small hole at the lowest point of the bulge into a bucket to relieve the weight. A clogged condensate line is the usual cause; we carry the parts to clear it on the first visit.'],
    hot: ['warn', 'This is a priority call. Phone (214) 555-0167.', 'With an infant, an older adult or someone with a medical condition in a hot house, we move you to the front of the dispatch board. Close blinds on the sunny side, run ceiling fans and keep everyone hydrated until we arrive.'],
    cold: ['warn', 'This is a priority call. Phone (214) 555-0167.', 'Below 55°F inside with someone vulnerable at home, we dispatch first. Keep doors to unused rooms closed and use space heaters only with three feet of clearance.'],
    try: ['ok', 'Try these four checks before you book.', 'Set the thermostat to Cool (or Heat) and 3 degrees past room temperature, and replace its batteries. Check the breaker for the outdoor unit and the furnace or air handler. Replace a clogged filter. Look for a tripped float switch in the drain pan. Still nothing after 15 minutes? Book online; we have openings today.']
  };
  const say = k => {
    const [c, h, t] = R[k];
    out.className = 'triage-out ' + c; out.replaceChildren(el('strong', '', h), el('p', '', t));
    const a = el('div', 'actions');
    a.innerHTML = k === 'try'
      ? `<a class="btn" href="book.html#cool">${svg('calendar-check')}Book a visit</a><a class="btn btn-ghost" href="tel:+12145550167">${svg('phone')}(214) 555-0167</a>`
      : k === 'gas' || k === 'co' ? '<span class="tag red">Call 911 first</span>' : `<a class="btn" href="tel:+12145550167">${svg('phone')}Call (214) 555-0167</a>`;
    out.append(a); out.hidden = false;
  };
  box.addEventListener('change', () => {
    const v = n => $(`[name=${n}]:checked`, box)?.value;
    $$('[data-q]', box).forEach(q => { q.hidden = true; });
    const show = n => { const q = $(`[data-q="${n}"]`, box); if (q) q.hidden = false; };
    show('1');
    if (!v('t1')) { out.hidden = true; return; }
    if (v('t1') === 'gas') return say('gas');
    if (v('t1') === 'co') return say('co');
    if (v('t1') === 'water') return say('water');
    show('2');
    if (!v('t2')) { out.hidden = true; return; }
    if (v('t2') === 'yes') return say(v('t1') === 'heat' ? 'cold' : 'hot');
    say('try');
  });
});

/* ---------- portal demo: track bar + table row click ---------- */
$$('[data-portal]').forEach(app => {
  const btns = $$('.app-side [role=tab]', app);
  btns.forEach(b => b.addEventListener('click', () => { const h = $('.app-head h3', $('#' + b.getAttribute('aria-controls'))); if (h) h.setAttribute('tabindex', '-1'); }));
});

/* ---------- copy the capability statement link / print ---------- */
$$('[data-print]').forEach(b => b.addEventListener('click', () => print()));

/* ---------- careers: preselect the role from its card ---------- */
$$('[data-role]').forEach(a => a.addEventListener('click', () => { const s = $('select[name=role]'); if (s) { s.value = a.dataset.role; s.dispatchEvent(new Event('change')); } }));

/* ---------- Comfort Club: plan buttons preselect the sign-up form ---------- */
$$('[data-pick]').forEach(a => a.addEventListener('click', () => { const s = $('select[name=plan]'); if (s) s.value = a.dataset.pick; }));

/* ---------- footer year ---------- */
$$('[data-year]').forEach(x => { x.textContent = String(NOW.getFullYear()); });
})();
