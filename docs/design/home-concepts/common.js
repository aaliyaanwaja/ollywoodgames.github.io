/* Home-screen concept mock-ups: shared data and pieces. Reads the real campaign (packs, story.js) and the real Daily Move
   bundle, then fakes one of two saves from the URL: ?s=1 a new player (fixture 1 won, Daily Move still locked),
   ?s=4 a returning player (fixtures 1-20 won, Daily Moves won on Mon and Tue). Today is Wed 23 Dec 2026. */
(function () {
  const Q = new URLSearchParams(location.search);
  const S = +(Q.get('s') || 4);
  const LV = window.OMT_LEVELS;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const chapters = [];
  LV.forEach((lv, i) => { const c = chapters[chapters.length - 1]; if (c && c.name === lv.season) c.to = i; else chapters.push({ name: lv.season, word: lv.seasonWord, from: i, to: i, n: chapters.length + 1 }); });
  chapters.forEach(c => { c.size = c.to - c.from + 1; c.comp = (LV[c.from].story || {}).comp || ''; });
  const PATTERN = [3, 2, 3, 1, 2, 3, 3, 2];
  const done = {};
  const DW = Q.get('dw') === '1';
  if (S === 1) done[0] = 2; else if (S === 2) [2, 3, 2, 3].forEach((v, i) => { done[i] = v; }); else if (S >= 4) for (let i = 0; i < 20; i++) done[i] = PATTERN[(i + 1) % 8];
  const rec = i => done[i];
  const unlocked = i => i === 0 || done[i - 1] != null;
  const next = LV.findIndex((_, i) => done[i] == null);
  const total = Object.values(done).reduce((a, b) => a + b, 0);
  const won = Object.keys(done).length;
  const cur = chapters.find(c => next >= c.from && next <= c.to);
  const chStats = c => { let w = 0, g = 0; for (let i = c.from; i <= c.to; i++) if (done[i] != null) { w++; g += done[i]; } return { won: w, stars: g, full: w === c.size, open: unlocked(c.from) }; };
  const no = i => (i < 9 ? '0' : '') + (i + 1);
  const story = i => LV[i].story || {};
  const situation = i => { const s = story(i); return [s.match, s.minute ? s.minute + '′' : '', s.score ? s.score.replace('-', '–') : ''].filter(Boolean).join(' · '); };

  /* the Daily Move for today, from the real bundle */
  const TODAY = '2026-12-23', WEEK = ['2026-12-21', '2026-12-22', '2026-12-23', '2026-12-24', '2026-12-25', '2026-12-26', '2026-12-27'];
  const dd = (window.OMT_DAILY.days || []).find(d => d.date === TODAY);
  const dailyWon = S === 4 ? { '2026-12-21': 11.2, '2026-12-22': 9.8 } : {};
  if (DW) dailyWon[TODAY] = 9.8;
  const PL = ['', 'One player', 'Two players', 'Three players', 'Four players', 'Five players', 'Six players'];
  const daily = {
    open: S >= 2, won: DW, bestT: DW ? '9.8' : null, takes: 6, bot: dd.bot, level: dd.level, n: dd.n, name: dd.level.name, players: PL[dd.level.order.length] || dd.level.order.length + ' players',
    gaffer: (Math.ceil(dd.bot * 1.2 * 10) / 10).toFixed(1), best: null, toGo: cur ? chStats(chapters[0]).won : 0,
    left: chapters[0].size - chStats(chapters[0]).won,
    week: WEEK.map((d, k) => ({ d, k: 'MTWTFSS'[k], cls: dailyWon[d] ? 'won' : d === TODAY ? 'today' : d < TODAY ? (S === 2 ? 'off' : 'miss') : 'future' }))
  };

  const svg = (d, cls) => '<svg class="ic' + (cls ? ' ' + cls : '') + '" viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>';
  const IC = {
    gear: svg('<circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/><path d="M12 2.8v3.2M12 18v3.2M2.8 12H6M18 12h3.2M5.5 5.5l2.3 2.3M16.2 16.2l2.3 2.3M5.5 18.5l2.3-2.3M16.2 7.8l2.3-2.3"/>'),
    lock: svg('<rect x="5.5" y="10.5" width="13" height="9.5" rx="1.5"/><path d="M8.5 10.5V7.6a3.5 3.5 0 0 1 7 0v2.9"/>'),
    next: svg('<path d="M4.5 12h14M13 6l6 6-6 6"/>'),
    chev: svg('<path d="M9.5 5.5l6.5 6.5-6.5 6.5"/>'),
    down: svg('<path d="M5.5 9.5l6.5 6.5 6.5-6.5"/>'),
    tick: svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
    clock: svg('<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4.2l2.8 1.8M9.5 3h5"/>'),
    today: svg('<rect x="4" y="5.5" width="16" height="14.5" rx="1.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/><path d="M9 14.5l2 2 4-4"/>'),
    list: svg('<path d="M9 6.5h11M9 12h11M9 17.5h11"/><path d="M4.5 6.5h.5M4.5 12h.5M4.5 17.5h.5" stroke-width="3"/>'),
    club: svg('<path d="M12 3.5l7 2.5v5.5c0 4.2-2.8 7.4-7 9-4.2-1.6-7-4.8-7-9V6z"/><path d="M9 11.5h6M12 8.5v6"/>'),
    page: svg('<path d="M6 3.5h8.5L19 8v12.5H6z"/><path d="M14 3.5V8.5h5M9 13h7M9 16.5h5"/>'),
    star: '<svg class="st" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.85 5.9 6.45.9-4.7 4.5 1.15 6.4L12 17.45 6.25 20.5l1.15-6.4-4.7-4.5 6.45-.9z"/></svg>'
  };
  const stars = (n, cls) => '<span class="stars' + (cls ? ' ' + cls : '') + '">' + [0, 1, 2].map(i => '<i class="' + (i < n ? 'on' : 'off') + '">' + IC.star + '</i>').join('') + '</span>';
  const weekHtml = (cls) => '<div class="wk ' + (cls || '') + '">' + daily.week.map(w => '<span class="wd ' + (daily.open ? w.cls : 'off') + '"><i>' + (daily.open && w.cls === 'won' ? IC.tick : '') + '</i><small>' + w.k + '</small></span>').join('') + '</div>';

  /* one fixture stub; the next fixture is marked, locked ones are greyed with a lock */
  function stubHtml(i, markNext) {
    const r = rec(i), open = unlocked(i), isNext = i === next && markNext;
    const end = r != null ? stars(r) : isNext ? '<em aria-label="Next">' + IC.next + '</em>' : !open ? IC.lock : '';
    return '<button class="stub' + (r != null ? ' done' : '') + (isNext ? ' nx' : '') + (!open ? ' lock' : '') + '"><b>' + no(i) + '</b><span>' + esc(LV[i].name) + '</span>' + end + '</button>';
  }
  /* a season with its header, progress bar and stubs; skip = a fixture index left out of the stubs (shown as the hero) */
  function seasonHtml(c, o) {
    o = o || {}; const st = chStats(c), shut = !st.open;
    let h = '<section class="sea' + (shut ? ' shut' : '') + '"><div class="sea-h"><span class="lbl soft">Season ' + c.n + ' · ' + esc(shut && o.firstShut ? 'Finish season ' + (c.n - 1) + ' to open' : c.comp || c.size + ' fixtures') + '</span>' +
      '<h2>' + esc(c.name) + '</h2>' + (shut ? IC.lock : '<span class="won">' + st.won + ' of ' + c.size + ' won</span>') + '</div>';
    if (!shut && o.prog !== false) h += '<div class="prog">' + Array.from({ length: c.size }, (_, k) => '<i class="' + (rec(c.from + k) != null ? 'on' : c.from + k === next ? 'nx' : '') + '"></i>').join('') + '</div>';
    if (o.before) h += o.before;
    let s = ''; for (let i = c.from; i <= c.to; i++) if (i !== o.skip) s += stubHtml(i, o.markNext !== false);
    return h + '<div class="stubs">' + s + '</div></section>';
  }

  const topbar = strip => '<header class="tbar">' + (strip ? '<div class="strip"><span>Official matchday programme</span><span>Repeatersbury Town</span></div>' : '') +
    '<div class="tb-row"><span class="title">' + (window.OMT_BRAND ? window.OMT_BRAND.line : 'One-Man Team') + '</span><span class="tally">' + IC.star + '<span>' + total + '<small>/180</small></span></span><button class="ib" aria-label="Options">' + IC.gear + '</button></div></header>';
  /* a line-up drawn from the real level data (pitch 50 x 60, their goal at the top), in the brief's printed style */
  function lineup(lv, o) {
    o = o || {}; const g = []; const R = 2.3;
    g.push('<rect x="-150" y="-20" width="350" height="100" fill="#2F7D4F"/>');
    for (let y = -10; y < 70; y += 10) g.push('<rect x="-150" y="' + y + '" width="350" height="5" fill="#2A7046"/>');
    g.push('<g fill="none" stroke="#FBF8F0" stroke-width=".45" opacity=".9"><path d="M11 -1v13h28v-13"/><path d="M18 -1v5h14v-5"/><path d="M19.5 12a6.5 6.5 0 0 0 11 0"/></g>');
    const k = lv.kit || {}, us = (k.us || ['#E4572E', '#F2EAD8']), th = (k.them || ['#14213D', '#8EC5D6']);
    const a0 = lv.att[lv.order[0]];
    if (lv.att.length > 1) { const a1 = lv.att[lv.order[1]]; g.push('<path d="M' + a0.x + ' ' + a0.y + 'L' + a1.x + ' ' + (a1.y - 3) + '" fill="none" stroke="#F2B705" stroke-width=".7" stroke-dasharray="1.6 1.2" stroke-linecap="round"/>'); }
    lv.att.forEach((a, i) => { if (i === lv.order[0]) return; g.push('<path d="M' + a.x + ' ' + a.y + 'l' + ((25 - a.x) * .25) + ' -9" fill="none" stroke="#FBF8F0" stroke-width=".6" stroke-dasharray=".1 1.6" stroke-linecap="round"/>'); });
    (lv.def || []).forEach(d => g.push('<circle cx="' + d.x + '" cy="' + d.y + '" r="' + R + '" fill="' + th[0] + '" stroke="' + th[1] + '" stroke-width=".55"/><circle cx="' + d.x + '" cy="' + d.y + '" r="' + (R + .3) + '" fill="none" stroke="#14213D" stroke-width=".35"/>'));
    g.push('<circle cx="25" cy="2.4" r="2.1" fill="#F2B705" stroke="#14213D" stroke-width=".45"/>');
    lv.att.forEach((a, i) => {
      const dec = a.role === 'decoy', c = dec ? '#8EC5D6' : us[0];
      if (i === lv.order[0]) g.push('<circle cx="' + a.x + '" cy="' + a.y + '" r="' + (R + 1.3) + '" fill="none" stroke="#F2B705" stroke-width=".7"/>');
      g.push('<circle cx="' + a.x + '" cy="' + a.y + '" r="' + R + '" fill="' + c + '" stroke="#14213D" stroke-width=".5"/><text x="' + a.x + '" y="' + (a.y + .95) + '" font-family="Barlow Condensed, sans-serif" font-weight="700" font-size="2.7" text-anchor="middle" fill="#14213D">' + a.num + '</text>');
    });
    g.push('<circle cx="' + (a0.x + 1.6) + '" cy="' + (a0.y - 2.1) + '" r=".95" fill="#FBF8F0" stroke="#14213D" stroke-width=".35"/>');
    const ys = lv.att.map(a => a.y).concat((lv.def || []).map(d => d.y)), xs = lv.att.map(a => a.x).concat((lv.def || []).map(d => d.x));
    const top = Math.max(-1, Math.min.apply(null, ys) - 7), bot = Math.min(61, Math.max.apply(null, ys) + 5);
    const l = Math.min(4, Math.min.apply(null, xs) - 5), r = Math.max(46, Math.max.apply(null, xs) + 5);
    return '<svg viewBox="' + l + ' ' + top + ' ' + (r - l) + ' ' + (bot - top) + '" preserveAspectRatio="xMidYMid meet" aria-hidden="true">' + g.join('') + '</svg>';
  }
  window.M = { lineup, DW, topbar, stubHtml, seasonHtml, S, LV, esc, chapters, rec, unlocked, next, total, won, cur, chStats, no, story, situation, daily, IC, stars, weekHtml,
    wordmark: window.OMT_BRAND ? window.OMT_BRAND.line : 'One-Man Team', club: 'Repeatersbury Town', dateLong: 'Wednesday 23 December', dateShort: 'Wed 23 Dec' };
})();
