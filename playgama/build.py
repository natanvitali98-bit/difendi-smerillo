# Crea playgama/index.html e il .zip da caricare su developer.playgama.com, partendo dalla beta.
# Stessa base della versione CrazyGames (niente account, niente link esterni, inglese + italiano),
# ma con l'SDK Playgama Bridge: game_ready a caricamento finito, pubblicità solo tra una partita e l'altra (mai all'avvio), pausa e suoni gestiti dal portale.
# Uso: python3 playgama/build.py
import re, os, sys, zipfile
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'crazygames'))
GDID = ''
s = open(os.path.join(QUI, '..', 'beta', 'index.html'), encoding='utf-8').read()

def sost(vecchio, nuovo, n=1):
    global s
    c = s.count(vecchio)
    if c != n: sys.exit(f'ERRORE: trovato {c} volte (attese {n}): {vecchio[:90]}')
    s = s.replace(vecchio, nuovo)

TESTA = r'''<script>
/* ===== versione Playgama ===== */
window.CG_BUILD = true; window.GD_BUILD = true;
(() => {
  // al server vanno solo il multiplayer (stanze) e il conteggio anonimo delle visite; account, classifiche, diario e aggiornamenti restano spenti
  const permesso = u => false;
  const blocca = u => { u = String(u); return permesso(u) ? false : /supabase\.co|version\.json|unpkg\.com|jsdelivr\.net|github\.io/.test(u); };
  const f0 = window.fetch.bind(window);
  window.fetch = (u, o) => blocca(u && u.url || u) ? Promise.resolve(new Response('null', {status: 503, headers: {'Content-Type': 'application/json'}})) : f0(u, o);
  window.open = () => null;
  try { localStorage.setItem('difendi-smerillo-home', '1'); localStorage.setItem('difendi-smerillo-voto', 'cg'); } catch(e){}
})();
</script>
<style id="cgNascondi">
/* parti che non servono su Playgama */
.cr-tab[data-tab="classifica"], .cr-tab[data-tab="amici"], #tAmi, #pfAcc, .fd-inv, .st-cond, .cl-card, #hmProf .pf-acc, [onclick*="privacy"], .acc-priv, #amInv { display: none !important; }
</style>
'''
sost('<meta charset="utf-8">', '<meta charset="utf-8">\n' + TESTA)
# niente manifest / icona da app installabile (il gioco gira dentro la pagina di CrazyGames)
s = re.sub(r'<link rel="manifest"[^>]*>', '', s)

# 1) schermata d'ingresso: niente account, solo il tocco per entrare (serve anche per accendere la musica)
sost("else { try { ACC.cancello(ld, () => { if (uscito) return; uscito = true; clearInterval(tiT); ld.classList.add('via'); setTimeout(() => ld.remove(), 420); }); } catch(e){ console.error(e); if (via){ via.hidden = false; via.onclick = esci; } } }",
     "else { if (via){ via.hidden = false; via.onclick = esci; } else esci(); }")
# 2) nessun obbligo di creare l'account, nessuna finestra account
sost("function devRegistrarsi(){ try { if (ACC.account) return false; }", "function devRegistrarsi(){ if (window.CG_BUILD) return false; try { if (ACC.account) return false; }")
sost("  function apri(tab, op = {}){ if (provaAttiva()){", "  function apri(tab, op = {}){ if (window.CG_BUILD) return; if (provaAttiva()){")
# 3) menu: niente schede Amici e Classifica
sost("['amici', 'amici', 'Amici', false], ['classifica', 'coppa', 'Classifica', false]];", "['amici', 'amici', 'Amici', false], ['classifica', 'coppa', 'Classifica', false]].filter(x => !window.CG_BUILD || !['classifica', 'amici'].includes(x[0]));")

sost("pgs = [...c.querySelectorAll('.cr-pg')];", "pgs = [...c.querySelectorAll('.cr-pg')].filter(p => !window.CG_BUILD || !['classifica', 'amici'].includes(p.dataset.tab) || (p.remove(), false));")

# 4) conteggio delle visite da CrazyGames (anonimo: un numero a caso per dispositivo, nessun dato personale)
sost("const DA = (() => { const m = /[?&]da=", "const DA = (() => { if (window.CG_BUILD) return 'playgama'; const m = /[?&]da=")
sost("vero = /github\\.io$/.test(location.hostname) && !/\\/beta\\//.test(location.pathname);", "vero = !!window.CG_BUILD || (/github\\.io$/.test(location.hostname) && !/\\/beta\\//.test(location.pathname));")

# 5) pulsante lingua nel pannello "Altro"
sost('''<button class="big alt" data-p="home">Indietro</button></div>`;
  } else if (pannello === 'profilo')''', '''<button class="big alt" onclick="cgPrivacy()">Privacy</button>
      ${window.CG_LINGUA === 'it' ? '<button class="big alt" onclick="cambiaLingua()">English</button>' : '<button class="big alt" onclick="cambiaLingua()">Italiano</button>'}
      <button class="big alt" data-p="home">Indietro</button></div>`;
  } else if (pannello === 'profilo')''')
sost('window.CG_BUILD = true;', '''window.CG_BUILD = true; window.CG_LINGUA = '@@LINGUA@@';
/* SDK di Playgama (Bridge): inizializzato dalla pagina esterna prima del gioco. Pubblicità solo tra una partita e l'altra e dopo un tocco, mai all'avvio */
(() => {
  const ok = () => !!(window.bridge && window.PG_OK);
  let prima = null, inviato = false;
  const zitto = on => { try { const A = window.SUONI_CG; if (!A) return; if (on){ if (prima === null) prima = A.muto; window.CG_MUTO = true; A.muto = true; } else { window.CG_MUTO = false; if (prima !== null){ A.muto = prima; prima = null; } } } catch(e){} };
  const pausa = () => { try { window.__rtPausa && window.__rtPausa(); } catch(e){} };
  if (ok()){
    try { bridge.platform.on(bridge.EVENT_NAME.AUDIO_STATE_CHANGED, on => zitto(!on)); } catch(e){}
    try { bridge.platform.on(bridge.EVENT_NAME.PAUSE_STATE_CHANGED, p => { if (p){ zitto(true); pausa(); } else zitto(false); }); } catch(e){}
    try { bridge.advertisement.on(bridge.EVENT_NAME.INTERSTITIAL_STATE_CHANGED, st => { if (st === 'opened'){ zitto(true); pausa(); } else if (st === 'closed' || st === 'failed') zitto(false); }); } catch(e){}
    const muto0 = () => { try { if (bridge.platform.isAudioEnabled === false){ if (window.SUONI_CG) zitto(true); else setTimeout(muto0, 100); } } catch(e){} }; muto0();
  }
  // game_ready: quando la schermata di caricamento sparisce e si può giocare
  let visto = false;
  const guarda = () => { if (inviato) return; const ld = document.getElementById('caricamento'); if (ld) visto = true;
    if (visto && (!ld || ld.classList.contains('via'))){ inviato = true; setTimeout(() => { try { ok() && bridge.platform.sendMessage('game_ready'); } catch(e){} }, ld ? 500 : 0); return; }
    setTimeout(guarda, 100); };
  setTimeout(guarda, 100);
  window.GD_PRONTO = () => {};
  window.GD_PUB = () => { try { if (ok()) bridge.advertisement.showInterstitial('match_end'); } catch(e){} };
  let giocato = false;
  window.CG_GP = on => { if (on) giocato = true; };
  let tocco = 0; for (const t of ['pointerup','keyup','touchend','click']) addEventListener(t, () => { tocco = Date.now(); }, true);
  window.GD_FRA = () => { if (giocato && Date.now() - tocco < 1500){ giocato = false; window.GD_PUB(); } };   // tra una partita e l'altra, solo subito dopo un tocco
  window.CG_CARICATO = () => {};
  // niente tasto Esc (sui portali chiude lo schermo intero): resta il tasto M per il menu
  addEventListener('keydown', e => { if (e.key === 'Escape'){ e.stopImmediatePropagation(); } }, true);
  // progressi: si salvano nello Storage di Playgama (una sola chiave, solo quando cambiano, al massimo ogni 4 secondi)
  if (ok()){
    const PREF = /^(difendi-smerillo|xds)/; let t = null;
    const salva = () => { t = null; const o = {}; try { for (let i = 0; i < localStorage.length; i++){ const k = localStorage.key(i); if (PREF.test(k)) o[k] = localStorage.getItem(k); } } catch(e){} const v = JSON.stringify(o); if (v === window.PG_ULT) return; window.PG_ULT = v; try { bridge.storage.set(['ds_save'], [v]); } catch(e){} };
    const cambia = () => { if (!t) t = setTimeout(salva, 4000); };
    const s0 = Storage.prototype.setItem, r0 = Storage.prototype.removeItem;
    Storage.prototype.setItem = function(k, v){ s0.call(this, k, v); try { if (this === localStorage && PREF.test(k)) cambia(); } catch(e){} };
    Storage.prototype.removeItem = function(k){ r0.call(this, k); try { if (this === localStorage && PREF.test(k)) cambia(); } catch(e){} };
    addEventListener('pagehide', salva); document.addEventListener('visibilitychange', () => { if (document.hidden) salva(); });
  }
  // su computer con il mouse: "Clicca" invece di "Tocca"
  try { if (matchMedia('(hover: hover) and (pointer: fine)').matches && !('ontouchstart' in window)){
    const NA = "(?!\\\\s+(a|ai|al|alla|allo|agli|all')(?=[\\\\s!.,:]|$))", IT = [[new RegExp('\\\\bTocca\\\\b' + NA, 'g'), 'Clicca'], [new RegExp('\\\\btocca\\\\b' + NA, 'g'), 'clicca'], [/\\bToccala\\b/g, 'Cliccala'], [/\\bToccane\\b/g, 'Cliccane']], EN = [[/\\bTap\\b/g, 'Click'], [/\\btap\\b/g, 'click']];
    const fix = n => { const L = window.CG_LINGUA === 'it' ? IT : EN; let v = n.nodeValue, w = v; for (const [r, x] of L) w = w.replace(r, x); if (w !== v) n.nodeValue = w; };
    const giro = root => { const it = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; while ((n = it.nextNode())) fix(n); };
    new MutationObserver(ms => { for (const m of ms){ if (m.type === 'characterData') fix(m.target); else m.addedNodes.forEach(n => n.nodeType === 3 ? fix(n) : n.nodeType === 1 && giro(n)); } }).observe(document.documentElement, {subtree: true, childList: true, characterData: true});
  } } catch(e){}
})();

/* privacy dentro il gioco (CrazyGames non permette link esterni) */
window.cgPrivacy = () => {
  const it = window.CG_LINGUA === 'it';
  const T = it ? {
    t: 'Privacy', agg: 'Ultimo aggiornamento: 23 novembre 2026',
    p: [['Chi è il responsabile', 'Natan Vitali, che ha creato il gioco. Per domande o richieste: Instagram <b>@smerillo_portal</b>.'],
        ['Progressi', 'I progressi e le impostazioni si salvano solo sul tuo dispositivo.'],
        ['Statistiche anonime', 'Contiamo le visite in modo anonimo: un codice casuale creato dal dispositivo, quando apri il gioco, le partite giocate, i passi della guida, la larghezza dello schermo e che arrivi da Playgama. Niente nome. Le teniamo sul nostro server (Supabase, Francoforte, UE) al massimo 24 mesi, per capire cosa migliorare.'],
        ['Partite con gli amici', 'Solo quando giochi online con il codice stanza, le mosse passano dal nostro server, legate solo al codice della stanza. Si cancellano da sole dopo alcune ore.'],
        ['Cosa non facciamo', 'Non chiediamo email, telefono, età o posizione. Non vendiamo né regaliamo dati a nessuno. La pubblicità la mostra Playgama: per i loro cookie e le loro scelte sulla privacy vale la privacy di Playgama.'],
        ['I tuoi diritti', 'Puoi chiederci di vedere, correggere o cancellare i dati, o di non usare le statistiche: scrivici su Instagram <b>@smerillo_portal</b>. Puoi anche fare reclamo al Garante per la protezione dei dati personali.']],
    ok: 'Chiudi' } : {
    t: 'Privacy', agg: 'Last updated: 23 November 2026',
    p: [['Who is responsible', 'Natan Vitali, who made the game. For questions or requests: Instagram <b>@smerillo_portal</b>.'],
        ['Progress', 'Your progress and settings are saved only on your device.'],
        ['Anonymous statistics', 'We count visits anonymously: a random code created by your device, when you open the game, matches played, guide steps, screen width and that you came from Playgama. No name. We keep them on our server (Supabase, Frankfurt, EU) for at most 24 months, to understand what to improve.'],
        ['Playing with friends', 'Only when you play online with a room code, the moves pass through our server, linked only to the room code. They are deleted automatically after a few hours.'],
        ['What we don\\'t do', 'We don\\'t ask for email, phone, age or location. We don\\'t sell or give data to anyone. Ads are shown by Playgama: their cookies and privacy choices follow the Playgama privacy policy.'],
        ['Your rights', 'You can ask us to see, correct or delete data, or to stop using statistics: message us on Instagram <b>@smerillo_portal</b>. You can also complain to your data protection authority.']],
    ok: 'Close' };
  const o = document.createElement('div');
  o.setAttribute('style', 'position:fixed;inset:0;z-index:2147483647;background:rgba(8,10,30,.82);display:flex;align-items:center;justify-content:center;padding:16px;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif');
  o.innerHTML = `<div style="background:#1b1f4b;color:#fff;border:3px solid #141433;border-radius:18px;max-width:560px;width:100%;max-height:88vh;overflow:auto;padding:20px 20px 16px;box-shadow:0 8px 0 #141433;line-height:1.45;font-size:15px">
    <h2 style="margin:0 0 2px;font-size:24px">${T.t}</h2><div style="opacity:.65;font-size:12px;margin-bottom:10px">Difendi Smerillo · ${T.agg}</div>
    ${T.p.map(([h, x]) => `<h3 style="margin:12px 0 3px;font-size:15px;color:#ffd03a">${h}</h3><p style="margin:0">${x}</p>`).join('')}
    <button type="button" style="margin-top:16px;width:100%;font:700 17px system-ui,sans-serif;color:#141433;background:#ffd03a;border:3px solid #141433;border-radius:14px;padding:10px;cursor:pointer">${T.ok}</button></div>`;
  o.querySelector('button').onclick = () => o.remove(); o.onclick = e => { if (e.target === o) o.remove(); };
  document.body.appendChild(o);
};
window.cambiaLingua = () => { try { localStorage.setItem('difendi-smerillo-lingua', window.CG_LINGUA === 'it' ? 'en' : 'it'); } catch(e){} location.reload(); };''')

sost("localStorage.setItem('difendi-smerillo-audio', v ? 'no' : 'si'); } catch(e){} } };\n})();", "localStorage.setItem('difendi-smerillo-audio', v ? 'no' : 'si'); } catch(e){} } };\n})();\nwindow.SUONI_CG = SUONI;")

# 5c) avvisi a CrazyGames: fine caricamento, inizio e fine partita; il loro "muto" vince sul nostro
sost("const passo = (p, t) => { bar.style.transition", "const passo = (p, t) => { try { window.PG_OK && bridge.setGameLoadingProgress(p); } catch(e){} bar.style.transition")
# E: no tap-to-enter gate on Playgama: the game enters by itself as soon as it is loaded
sost("if (navigator.webdriver && !forzaGate) setTimeout(esci, 1200);", "if (window.PG_OK || (navigator.webdriver && !forzaGate)) setTimeout(esci, window.PG_OK ? 200 : 1200);")
sost("function mostraMenu(", "function mostraMenu(){ try { window.GD_FRA && GD_FRA(); } catch(e){} return mostraMenu0.apply(this, arguments); }\nfunction mostraMenu0(")
sost("function nuovaPartita(", "function nuovaPartita(){ try { window.CG_GP && CG_GP(true); } catch(e){} return nuovaPartita0.apply(this, arguments); }\nfunction nuovaPartita0(")
sost("function apri(modo){ provenienza = 'menu';", "function apri(modo){ try { window.CG_GP && CG_GP(true); } catch(e){} provenienza = 'menu';")
sost("function apri(dopo){ APRI_DOPO = dopo || null;", "function apri(dopo){ try { window.CG_GP && CG_GP(true); } catch(e){} APRI_DOPO = dopo || null;")

sost("set muto(v){ muto = v;", "set muto(v){ if (!v && window.CG_MUTO) return; muto = v;")

# 6) testi in inglese (CrazyGames chiede l'inglese come lingua principale)
from traduci import traduci_html
s_en, n = traduci_html(s)
print('testi tradotti:', n)
s_it = s.replace('@@LINGUA@@', 'it').replace('@@GDID@@', GDID); s_en = s_en.replace('@@LINGUA@@', 'en').replace('@@GDID@@', GDID)


# 7) due pagine, una per lingua, senza document.write (che cancellerebbe i collegamenti del Bridge con la piattaforma):
#    il Bridge si carica per primo, si avvia, rimette a posto i progressi dallo Storage di Playgama,
#    sceglie la lingua (quella scelta dal giocatore, se no quella della piattaforma) e solo dopo fa partire il gioco
def pagina(html, mia, altra):
    assert html.count('<meta charset="utf-8">') >= 1
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<script src="https://bridge.playgama.com/v2/stable/playgama-bridge.js"></script>\n<style id="pgNascondi">html{visibility:hidden}</style>', 1)
    n = html.count('<script>')
    html = html.replace('<script>', '<script type="text/x-pg">')
    avvio = """<script>
(function(){
  var MIA = '@@MIA@@', ALTRA = '@@ALTRA@@', fatto = false;
  function lingua(){ var L = null; try { L = localStorage.getItem('difendi-smerillo-lingua'); } catch(e){}
    if (L !== 'it' && L !== 'en'){ var n = ''; try { n = window.PG_OK ? (bridge.platform.language || '') : ''; } catch(e){} if (!n) n = (navigator.languages && navigator.languages[0]) || navigator.language || ''; L = /^it/i.test(n) ? 'it' : 'en'; }
    return L; }
  function parti(){
    if (lingua() !== MIA){ location.replace(ALTRA + location.search); return; }
    var ss = [].slice.call(document.querySelectorAll('script[type="text/x-pg"]'));
    for (var i = 0; i < ss.length; i++){ var o = ss[i], x = document.createElement('script'); x.text = o.text; o.parentNode.replaceChild(x, o); }
    var st = document.getElementById('pgNascondi'); if (st) st.remove();
  }
  function fine(d){ if (fatto) return; fatto = true;
    if (d){ try { var o = typeof d === 'string' ? JSON.parse(d) : d; window.PG_ULT = JSON.stringify(o); for (var k in o) localStorage.setItem(k, o[k]); } catch(e){} }
    parti(); }
  setTimeout(function(){ fine(null); }, 10000);
  try { bridge.initialize().then(function(){ window.PG_OK = true; try { bridge.setGameLoadingProgress(5); } catch(e){}
    try { bridge.storage.get(['ds_save']).then(function(r){ fine(r && r[0]); }).catch(function(){ fine(null); }); } catch(e){ fine(null); } }).catch(function(){ fine(null); }); } catch(e){ fine(null); }
})();
</script>""".replace('@@MIA@@', mia).replace('@@ALTRA@@', altra)
    return html + '\n' + avvio + '\n', n

os.makedirs(os.path.join(QUI, 'prove'), exist_ok=True)   # copie separate per i test (non si caricano)
open(os.path.join(QUI, 'prove', 'it.html'), 'w', encoding='utf-8').write(s_it)
open(os.path.join(QUI, 'prove', 'en.html'), 'w', encoding='utf-8').write(s_en)
p_en, n1 = pagina(s_en, 'en', 'it.html'); p_it, n2 = pagina(s_it, 'it', 'index.html')
print('script rimandati:', n1, n2)
out = os.path.join(QUI, 'index.html'); out_it = os.path.join(QUI, 'it.html')
open(out, 'w', encoding='utf-8').write(p_en); open(out_it, 'w', encoding='utf-8').write(p_it)
CONF = '{\n  "advertisement": {\n    "minimumDelayBetweenInterstitial": 60,\n    "interstitial": {\n      "placementFallback": "match_end",\n      "placements": [ { "id": "match_end" } ]\n    }\n  }\n}\n'
open(os.path.join(QUI, 'playgama-bridge-config.json'), 'w').write(CONF)
with zipfile.ZipFile(os.path.join(QUI, 'difendi-smerillo-playgama.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
  z.write(out, 'index.html'); z.write(out_it, 'it.html'); z.write(os.path.join(QUI, 'playgama-bridge-config.json'), 'playgama-bridge-config.json')
print('ok', out, round(len(p_en.encode()) / 1e6, 2), 'MB')
