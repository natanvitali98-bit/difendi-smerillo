# Crea le versioni per i portali di giochi senza SDK (Y8, GameJolt, Newgrounds) partendo dalla beta.
# Uso: python3 portali/build.py y8 gamejolt newgrounds
# Stessa base della versione CrazyGames (niente account, niente link esterni, inglese + italiano),
# Stessa base di CrazyGames/GameDistribution (niente account, niente link esterni, inglese + italiano), ma senza pubblicità.
import re, os, sys, zipfile
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, '..', 'crazygames'))
PORTALI = sys.argv[1:] or ['y8', 'gamejolt', 'newgrounds']
NOMI = {'y8':'Y8', 'gamejolt':'Game Jolt', 'newgrounds':'Newgrounds', 'itch':'itch.io', 'kongregate':'Kongregate', 'armorgames':'Armor Games', 'addictinggames':'Addicting Games'}
# siti che non vogliono sistemi di account esterni: qui niente account e niente classifica, restano le stanze con gli amici e (solo con il sì) il conteggio anonimo
SENZA_ACCOUNT = {'kongregate', 'armorgames', 'addictinggames'}
NOACC = bool(set(PORTALI) & SENZA_ACCOUNT)
if NOACC and set(PORTALI) - SENZA_ACCOUNT: sys.exit('Costruisci a parte i siti senza account')
GDID = ''
s = open(os.path.join(QUI, '..', 'beta', 'index.html'), encoding='utf-8').read()

def sost(vecchio, nuovo, n=1):
    global s
    c = s.count(vecchio)
    if c != n: sys.exit(f'ERRORE: trovato {c} volte (attese {n}): {vecchio[:90]}')
    s = s.replace(vecchio, nuovo)

TESTA = r'''<script>
/* ===== versione per i portali di giochi ===== */
window.CG_BUILD = true; window.GD_BUILD = true;
(() => {
  // sui portali funzionano anche account (facoltativo) e classifica; restano spenti solo gli aggiornamenti automatici e i link esterni
  // il server si usa solo se il giocatore ha detto sì all'avviso iniziale (regola dei portali: avviso + possibilità di dire no)
  const consenso = () => { try { return localStorage.getItem('difendi-smerillo-server') === 'si'; } catch(e){ return false; } };
  const permesso = u => consenso() && /supabase\.co\/rest\/v1\/rpc\//.test(u);
  const blocca = u => { u = String(u); return permesso(u) ? false : /supabase\.co|version\.json|unpkg\.com|jsdelivr\.net|github\.io/.test(u); };
  const f0 = window.fetch.bind(window);
  window.fetch = (u, o) => blocca(u && u.url || u) ? Promise.resolve(new Response('null', {status: 503, headers: {'Content-Type': 'application/json'}})) : f0(u, o);
  window.open = () => null;
  // nessun clic porta fuori dal sito che ospita il gioco
  addEventListener('click', e => { const l = e.target.closest && e.target.closest('a[href]'); if (l && /^https?:/i.test(l.getAttribute('href'))) e.preventDefault(); }, true);
  try { localStorage.setItem('difendi-smerillo-home', '1'); localStorage.setItem('difendi-smerillo-voto', 'cg'); } catch(e){}
})();
</script>
<style id="cgNascondi">
/* parti che non servono sui portali */
.fd-inv, .st-cond, [onclick*="privacy"], .acc-priv, #amInv { display: none !important; }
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
# 3) menu: niente schede Amici e Classifica
# menu: Amici e Classifica restano (la classifica funziona anche dai portali)
sost("const rete = () => /github\\.io$/.test(location.hostname) ||", "const rete = () => !!window.CG_BUILD || /github\\.io$/.test(location.hostname) ||")


# 4) conteggio delle visite da CrazyGames (anonimo: un numero a caso per dispositivo, nessun dato personale)
sost("const DA = (() => { const m = /[?&]da=", "const DA = (() => { if (window.CG_BUILD) return window.PORTALE || 'portale'; const m = /[?&]da=")
sost("vero = /github\\.io$/.test(location.hostname) && !/\\/beta\\//.test(location.pathname);", "vero = !!window.CG_BUILD || (/github\\.io$/.test(location.hostname) && !/\\/beta\\//.test(location.pathname));")

# 5) pulsante lingua nel pannello "Altro"
sost('''<button class="big alt" data-p="home">Indietro</button></div>`;
  } else if (pannello === 'profilo')''', '''<button class="big alt" onclick="cgPrivacy()">Privacy</button>
      <button class="big alt" onclick="cgConsenso(true)">${window.CG_LINGUA === 'it' ? 'Server e classifica' : 'Server and leaderboard'}</button>
      ${window.CG_LINGUA === 'it' ? '<button class="big alt" onclick="cambiaLingua()">🌐 English</button>' : '<button class="big alt" onclick="cambiaLingua()">🌐 Italiano</button>'}
      <button class="big alt" data-p="home">Indietro</button></div>`;
  } else if (pannello === 'profilo')''')
sost('window.CG_BUILD = true;', '''window.CG_BUILD = true; window.CG_LINGUA = '@@LINGUA@@';
/* versione per i portali: niente pubblicità, niente SDK */
window.PORTALE = '@@PORTALE@@'; window.GD_PUB = () => {}; window.GD_FRA = () => {}; window.CG_GP = () => {}; window.CG_CARICATO = () => {};

/* privacy dentro il gioco (CrazyGames non permette link esterni) */
window.cgPrivacy = () => {
  const it = window.CG_LINGUA === 'it';
  const T = it ? {
    t: 'Privacy', agg: 'Ultimo aggiornamento: 23 novembre 2026',
    p: [['Chi è il responsabile', 'Natan Vitali, che ha creato il gioco. Per domande o richieste: Instagram <b>@smerillo_portal</b>.'],
        ['Progressi e account', 'I progressi si salvano sul tuo dispositivo. Se crei un account (facoltativo), il nome che scegli e i progressi si salvano anche sul nostro server, per non perderli e per la classifica. Puoi cancellarlo quando vuoi.'],
        ['Statistiche anonime', 'Contiamo le visite in modo anonimo: un codice casuale creato dal dispositivo, quando apri il gioco, le partite giocate, i passi della guida, la larghezza dello schermo e da quale sito di giochi arrivi (@@NOMEP@@). Niente nome. Le teniamo sul nostro server (Supabase, Francoforte, UE) al massimo 24 mesi, per capire cosa migliorare.'],
        ['Partite con gli amici', 'Solo quando giochi online con il codice stanza, le mosse passano dal nostro server, legate solo al codice della stanza. Si cancellano da sole dopo alcune ore.'],
        ['Cosa non facciamo', 'Non chiediamo email, telefono, età o posizione. Non vendiamo né regaliamo dati a nessuno. Il gioco non mostra pubblicità.'],
        ['I tuoi diritti', 'Puoi chiederci di vedere, correggere o cancellare i dati, o di non usare le statistiche: scrivici su Instagram <b>@smerillo_portal</b>. Puoi anche fare reclamo al Garante per la protezione dei dati personali.']],
    ok: 'Chiudi' } : {
    t: 'Privacy', agg: 'Last updated: 23 November 2026',
    p: [['Who is responsible', 'Natan Vitali, who made the game. For questions or requests: Instagram <b>@smerillo_portal</b>.'],
        ['Progress and account', 'Progress is saved on your device. If you create an account (optional), the name you choose and your progress are also saved on our server, so you don\\'t lose them and for the leaderboard. You can delete it any time.'],
        ['Anonymous statistics', 'We count visits anonymously: a random code created by your device, when you open the game, matches played, guide steps, screen width and which game site you came from (@@NOMEP@@). No name. We keep them on our server (Supabase, Frankfurt, EU) for at most 24 months, to understand what to improve.'],
        ['Playing with friends', 'Only when you play online with a room code, the moves pass through our server, linked only to the room code. They are deleted automatically after a few hours.'],
        ['What we don\\'t do', 'We don\\'t ask for email, phone, age or location. We don\\'t sell or give data to anyone. The game shows no ads.'],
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
/* avviso all'avvio: classifica, account e statistiche anonime passano dal nostro server solo se il giocatore dice sì */
window.cgConsenso = (forza) => {
  let v = null; try { v = localStorage.getItem('difendi-smerillo-server'); } catch(e){}
  if (v && !forza) return;
  const it = window.CG_LINGUA === 'it';
  const T = it ? {t:'Prima di giocare', p:'Classifica, account (facoltativo) e statistiche anonime usano il nostro server (Supabase, UE). Nessun nome reale, nessuna pubblicità. Se dici no il gioco funziona lo stesso, ma senza classifica e senza account: nessun dato viene inviato.', si:'Va bene', no:'No, grazie', pv:'Leggi la privacy', nota:'Puoi cambiare idea dal menu ··· (Altro).'}
                 : {t:'Before you play', p:'Leaderboard, (optional) account and anonymous statistics use our server (Supabase, EU). No real names, no ads. If you say no the game works the same, without leaderboard and account: no data is sent.', si:'OK', no:'No, thanks', pv:'Read the privacy notice', nota:'You can change your mind from the ··· (More) menu.'};
  const o = document.createElement('div');
  o.setAttribute('style', 'position:fixed;inset:0;z-index:2147483646;background:rgba(8,10,30,.86);display:flex;align-items:center;justify-content:center;padding:16px;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif');
  o.innerHTML = `<div style="background:#1b1f4b;color:#fff;border:3px solid #141433;border-radius:18px;max-width:440px;width:100%;padding:20px;box-shadow:0 8px 0 #141433;line-height:1.4;font-size:15px">
    <h2 style="margin:0 0 8px;font-size:22px;color:#ffd03a">${T.t}</h2><p style="margin:0 0 14px">${T.p}</p>
    <button type="button" data-k="si" style="width:100%;font:700 17px system-ui,sans-serif;color:#141433;background:#ffd03a;border:3px solid #141433;border-radius:14px;padding:10px;cursor:pointer;margin-bottom:8px">${T.si}</button>
    <button type="button" data-k="no" style="width:100%;font:700 16px system-ui,sans-serif;color:#fff;background:#3a3f7a;border:3px solid #141433;border-radius:14px;padding:9px;cursor:pointer">${T.no}</button>
    <div style="display:flex;justify-content:space-between;gap:8px;margin-top:10px;font-size:12px;opacity:.8"><a href="#" data-k="pv" style="color:#ffd03a">${T.pv}</a><span>${T.nota}</span></div></div>`;
  o.addEventListener('click', e => { const k = e.target.closest('[data-k]'); if (!k) return; e.preventDefault(); if (k.dataset.k === 'pv'){ window.cgPrivacy(); return; }
    try { localStorage.setItem('difendi-smerillo-server', k.dataset.k); } catch(er){} o.remove(); if (forza || k.dataset.k === 'si') location.reload(); });
  (document.body || document.documentElement).appendChild(o);
};
addEventListener('DOMContentLoaded', () => setTimeout(() => window.cgConsenso(), 300));
window.cambiaLingua = () => { try { localStorage.setItem('difendi-smerillo-lingua', window.CG_LINGUA === 'it' ? 'en' : 'it'); } catch(e){} location.reload(); };''')

sost("localStorage.setItem('difendi-smerillo-audio', v ? 'no' : 'si'); } catch(e){} } };\n})();", "localStorage.setItem('difendi-smerillo-audio', v ? 'no' : 'si'); } catch(e){} } };\n})();\nwindow.SUONI_CG = SUONI;")

# 5c) avvisi a CrazyGames: fine caricamento, inizio e fine partita; il loro "muto" vince sul nostro
sost("else { if (via){ via.hidden = false; via.onclick = esci; } else esci(); }", "else { if (via){ via.hidden = false; via.onclick = () => { try { window.GD_PUB && GD_PUB(); } catch(e){} esci(); }; } else esci(); }")
sost("function mostraMenu(", "function mostraMenu(){ try { window.GD_FRA && GD_FRA(); } catch(e){} return mostraMenu0.apply(this, arguments); }\nfunction mostraMenu0(")
sost("function nuovaPartita(", "function nuovaPartita(){ try { window.CG_GP && CG_GP(true); } catch(e){} return nuovaPartita0.apply(this, arguments); }\nfunction nuovaPartita0(")
sost("function apri(modo){ provenienza = 'menu';", "function apri(modo){ try { window.CG_GP && CG_GP(true); } catch(e){} provenienza = 'menu';")
sost("function apri(dopo){ APRI_DOPO = dopo || null;", "function apri(dopo){ try { window.CG_GP && CG_GP(true); } catch(e){} APRI_DOPO = dopo || null;")

sost("set muto(v){ muto = v;", "set muto(v){ if (!v && window.CG_MUTO) return; muto = v;")

if NOACC:
    sost("const permesso = u => consenso() && /supabase\\.co\\/rest\\/v1\\/rpc\\//.test(u);", "const permesso = u => /supabase\\.co\\/rest\\/v1\\/rpc\\/ds_stanza_[a-z_]+$/.test(u) || consenso() && /supabase\\.co\\/rest\\/v1\\/rpc\\/ds_traccia$/.test(u);")
    sost("  function apri(tab, op = {}){ if (provaAttiva()){", "  function apri(tab, op = {}){ if (window.CG_BUILD) return; if (provaAttiva()){")
    sost("['amici', 'amici', 'Amici', false], ['classifica', 'coppa', 'Classifica', false]];", "['amici', 'amici', 'Amici', false], ['classifica', 'coppa', 'Classifica', false]].filter(x => x[0] !== 'classifica');")
    sost("pgs = [...c.querySelectorAll('.cr-pg')];", "pgs = [...c.querySelectorAll('.cr-pg')].filter(p => p.dataset.tab !== 'classifica' || (p.remove(), false));")
    sost(".fd-inv, .st-cond, [onclick*", ".cr-tab[data-tab=\"classifica\"], #pfAcc, .cl-card, #hmProf .pf-acc, .fd-inv, .st-cond, [onclick*")
    sost("'Server e classifica' : 'Server and leaderboard'", "'Statistiche' : 'Statistics'")
    sost("['Progressi e account', 'I progressi si salvano sul tuo dispositivo. Se crei un account (facoltativo), il nome che scegli e i progressi si salvano anche sul nostro server, per non perderli e per la classifica. Puoi cancellarlo quando vuoi.']", "['Progressi', 'I progressi e le impostazioni si salvano solo sul tuo dispositivo.']")
    sost("['Progress and account', 'Progress is saved on your device. If you create an account (optional), the name you choose and your progress are also saved on our server, so you don\\'t lose them and for the leaderboard. You can delete it any time.']", "['Progress', 'Your progress and settings are saved only on your device.']")
    sost("Classifica, account (facoltativo) e statistiche anonime usano il nostro server (Supabase, UE). Nessun nome reale, nessuna pubblicità. Se dici no il gioco funziona lo stesso, ma senza classifica e senza account: nessun dato viene inviato.", "Possiamo contare le visite in modo anonimo sul nostro server (Supabase, UE)? Ci aiuta a migliorare il gioco. Se dici no il gioco funziona uguale e non contiamo niente.")
    sost("Leaderboard, (optional) account and anonymous statistics use our server (Supabase, EU). No real names, no ads. If you say no the game works the same, without leaderboard and account: no data is sent.", "May we count visits anonymously on our own server (Supabase, EU)? It helps us improve the game. If you say no, the game works just the same and nothing is counted.")

# 6) testi in inglese (CrazyGames chiede l'inglese come lingua principale)
from traduci import traduci_html
s_en, n = traduci_html(s)
print('testi tradotti:', n)
BASE_IT, BASE_EN = s, s_en
import base64
b64 = lambda x: base64.b64encode(x.encode('utf-8')).decode('ascii')
VIEW = re.search(r'<meta name="viewport"[^>]*>', BASE_IT).group()
import json
Y8T = {
  'it': {'tit':'Account Y8', 'dentro':'Sei entrato con Y8 come', 'esci':'Esci da Y8', 'chiudi':'Chiudi', 'accedi':'Accedi con Y8',
         'cl':'Classifiche Y8', 'clsub':'Le classifiche sono quelle di Y8: entra con il tuo account Y8 per comparire.', 'fuori':'Non sei entrato',
         'tab':{'livello':'Livello (esperienza)', 'stelle':'Stelle nelle missioni', 'assedio':'Assedio (tappa migliore)', 'gloria':'Conquista (gloria)'}},
  'en': {'tit':'Y8 account', 'dentro':'You are signed in with Y8 as', 'esci':'Sign out of Y8', 'chiudi':'Close', 'accedi':'Sign in with Y8',
         'cl':'Y8 leaderboards', 'clsub':'These are Y8 leaderboards: sign in with your Y8 account to appear on them.', 'fuori':'Not signed in',
         'tab':{'livello':'Level (experience)', 'stelle':'Mission stars', 'assedio':'Siege (best stage)', 'gloria':'Conquest (glory)'}}}
Y8JS = r"""<script>
(() => {
  const T = @@T@@, sdk = () => window.Y8SDK || null, utente = () => { try { return sdk() ? sdk().getUser() : null; } catch(e){ return null; } };
  const esc = t => String(t || '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const login = () => { try { sdk() && sdk().login(); } catch(e){} };
  function finestra(html){ let o = document.getElementById('y8Ov'); if (!o){ o = document.createElement('div'); o.id = 'y8Ov'; o.style.cssText = 'position:fixed;inset:0;z-index:100010;background:rgba(14,22,70,.62);display:flex;align-items:center;justify-content:center;padding:14px'; o.addEventListener('click', e => { if (e.target === o) o.remove(); }); document.body.append(o); }
    o.innerHTML = '<div class="dlg box" style="width:min(420px,100%);text-align:center">' + html + '</div>'; return o; }
  window.Y8ACC = () => { const u = utente(); if (!u){ login(); return; }
    const o = finestra('<h2>' + T.tit + '</h2><p>' + T.dentro + ' <b>' + esc(u.nickname) + '</b></p><button type="button" class="big alt" data-esci>' + T.esci + '</button><button type="button" class="big" data-chiudi>' + T.chiudi + '</button>');
    o.querySelector('[data-esci]').onclick = () => { try { sdk().logout(); } catch(e){} o.remove(); }; o.querySelector('[data-chiudi]').onclick = () => o.remove(); };
  const valori = () => { const j = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch(e){ return null; } };
    const mis = j('difendi-smerillo-missioni') || {}, pr = j('difendi-smerillo-profilo') || {}, cas = j('difendi-smerillo-casata');
    return {livello: pr.xp || 0, stelle: Object.values(mis).reduce((a, m) => a + ((m && m.stelle) || 0), 0), assedio: +(localStorage.getItem('difendi-smerillo-assedio') || 0) || 0, gloria: (cas && cas.gloria) || 0}; };
  const inviati = {}; let tabelle = null;
  async function inviaPunti(){ if (!utente() || !sdk()) return; try { if (!tabelle) tabelle = await sdk().getLeaderboards(); } catch(e){ return; }
    const v = valori(); for (const t of Object.keys(v)){ if (!tabelle.includes(t) || !(v[t] > 0) || inviati[t] === v[t]) continue; try { await sdk().saveLeaderboardScore({table: t, points: Math.round(v[t]), highest: true}); inviati[t] = v[t]; } catch(e){} } }
  window.Y8CL = box => { const u = utente();
    box.innerHTML = '<div class="cl-card' + (u ? '' : ' off') + '"><span><b>' + (u ? esc(u.nickname) : T.fuori) + '</b><small>' + T.clsub + '</small></span>' + (u ? '' : '<button type="button" class="cl-acc" data-y8in>' + T.accedi + '</button>') + '</div>'
      + '<div style="display:flex;flex-direction:column;gap:8px;margin-top:10px">' + Object.keys(T.tab).map(t => '<button type="button" class="big" data-y8t="' + t + '">' + T.tab[t] + '</button>').join('') + '</div>';
    const bi = box.querySelector('[data-y8in]'); if (bi) bi.onclick = () => login();
    box.querySelectorAll('[data-y8t]').forEach(b => b.onclick = () => { try { sdk() && sdk().showLeaderboard({table: b.dataset.y8t, highest: true}); } catch(e){} });
    inviaPunti(); };
  addEventListener('y8sdk.ready', () => setTimeout(() => { try { sdk() && sdk().onAuth(() => { inviaPunti(); try { document.querySelectorAll('.cl-card').length && window.Y8CL && 0; } catch(e){} }); } catch(e){} }, 0));
  setInterval(inviaPunti, 30000); document.addEventListener('visibilitychange', () => { if (document.hidden) inviaPunti(); });
})();
</script>
"""
for P in PORTALI:
  rep = lambda t, L: t.replace('@@LINGUA@@', L).replace('@@PORTALE@@', P).replace('@@NOMEP@@', NOMI.get(P, P))
  s_it, s_en2 = rep(BASE_IT, 'it'), rep(BASE_EN, 'en')
  if P == 'addictinggames':
    # regola del sito: nessun tracciamento. Niente avviso e niente conteggio, restano solo le stanze con gli amici
    NT = "<script>try { localStorage.setItem('difendi-smerillo-server', 'no'); } catch(e){}</script>"
    s_it, s_en2 = [x.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + NT, 1).replace("|| consenso() && /supabase", "|| false && /supabase") for x in (s_it, s_en2)]
  if P == 'y8':
    # SDK minimo di Y8 (richiesto dal portale): solo inizializzazione, niente pubblicità e niente login automatico
    gid, aid = os.environ.get('Y8_GAME_ID', ''), os.environ.get('Y8_APP_ID', '')
    if not gid: print('ATTENZIONE: manca Y8_GAME_ID')
    SDK = ('<script src="https://cdn.y8.com/minimal-sdk/2-0/y8.min.js" async></script>\n<script>\n'
      'window.addEventListener("y8sdk.ready", function(){ try { var y = y8.sdk(); window.Y8SDK = y; '
      'y.init({appId: "' + aid + '", autoLogin: true}, {gameId: "' + gid + '", preloadAdBreaks: "off", sound: "on", onReady: function(){}}); } catch(e){} }, {once: true});\n'
      'if (window.y8 && window.y8.emitReadyEvent) window.y8.emitReadyEvent();\n</script>\n')
    s_it, s_en2 = [x.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + SDK, 1) for x in (s_it, s_en2)]
    # account e classifica di Y8 (regola Y8: chi offre account deve usare il login Y8). Il nostro account resta spento su Y8.
    def y8acc(x, L):
      for v, n in [("function apri(tab, op = {}){", "function apri(tab, op = {}){ if (window.Y8ACC) return window.Y8ACC(tab);"),
                   ("function classifica(box){ if (!box) return;", "function classifica(box){ if (!box) return; if (window.Y8CL) return window.Y8CL(box);")]:
        if x.count(v) != 1: sys.exit('ERRORE y8: ' + v)
        x = x.replace(v, n)
      T = Y8T[L]
      js = Y8JS.replace('@@T@@', json.dumps(T, ensure_ascii=False))
      return x.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + js, 1)
    s_it, s_en2 = y8acc(s_it, 'it'), y8acc(s_en2, 'en')
  doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">{VIEW}<title>Difendi Smerillo</title></head>
<body style="margin:0;background:#0b0f2e">
<script type="text/plain" id="v-it">{b64(s_it)}</script>
<script type="text/plain" id="v-en">{b64(s_en2)}</script>
<script>
(function(){{
  var L = null; try {{ L = localStorage.getItem('difendi-smerillo-lingua'); }} catch(e){{}}
  if (L !== 'it' && L !== 'en'){{ var n = (navigator.languages && navigator.languages[0]) || navigator.language || ''; L = /^it/i.test(n) ? 'it' : 'en'; }}
  var b = atob(document.getElementById('v-' + L).textContent), u = new Uint8Array(b.length);
  for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  var html = new TextDecoder('utf-8').decode(u);
  setTimeout(function(){{ document.open(); document.write(html); document.close(); }}, 0);
}})();
</script>
</body></html>'''
  d = os.path.join(QUI, P); os.makedirs(d, exist_ok=True)
  open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
  with zipfile.ZipFile(os.path.join(QUI, f'difendi-smerillo-{P}.zip'), 'w', zipfile.ZIP_DEFLATED) as z: z.write(os.path.join(d, 'index.html'), 'index.html')
  print('ok', P, round(len(doc.encode()) / 1e6, 2), 'MB')
