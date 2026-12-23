# Builds the scroll-story home page for every language from tr/index.html.
# Usage: python3 _story.py   (tr/index.html is the template and is left untouched)
import re, os, json, glob, html

B = 'https://pillowbrawl.com'
LANGS = ['en','tr','de','es','fr','pt','it','id','ja']
tpl = open('tr/index.html', encoding='utf-8').read()

# Turkish strings in the template, in a fixed order -> keys
TR = [
 ('lang', '<html lang="tr">'),
 ('logo', '<img src="/img/icon.jpg" alt="">Yastık Savaşı</a>'),
 ('dl', '>Ücretsiz indir</a>\n</div>'),
 ('l1', '<span class="l1">Işıklar söndü.</span>'),
 ('l2', '<span class="l2">Yastık savaşı başladı!</span>'),
 ('hp', '<p>Arkadaşını odaya çağır, yastığını kap ve herkes uyuyana kadar kapış. Online, 5 kişilik ya da bire bir.</p>'),
 ('as1', "<small>App Store'dan</small>İndir</span>"),
 ('gp1', "<small>Google Play'den</small>İndir</span>"),
 ('hint', '<div class="hint">Aşağı kaydır ↓</div>'),
 ('h1', '<h2>5 oyuncu.<br><em>Tek yatak.</em></h2><p>Arkadaşını davet et ya da dünyanın her yerinden rakiplerle saniyeler içinde eşleş.</p>'),
 ('h2', '<h2>Vur, kaç,<br><em>uyut!</em></h2><p>Her vuruş rakibin uyku çubuğunu doldurur. Çubuğu dolan uyuyakalır.</p>'),
 ('cnt0', '<span id="cntl">Odada</span>'),
 ('alarm', '<div class="big">EYVAH,<br>ANNEM GELİYOR!</div>'),
 ('mom', 'Herkes yatağa! <b>Yakalanan yanar.</b>'),
 ('win', "<h2>SON AYAKTA<br>KALAN SEN OL!</h2><p>Kupa topla, Uykucu'dan Efsane'ye kadar ligleri tırman.</p>"),
 ('ch', '<h2>10 karakter,<br>10 süper güç</h2>\n  <p class="sub">Karakterine dokun, süper gücünü gör.</p>'),
 ('mo', '<h2>Online modlar</h2>\n  <p class="sub">Hepsi gerçek oyuncularla, online.</p>'),
 ('m1', '<span class="tag">5 KİŞİ</span><h3>Son Ayakta Kalan</h3><p>Yataktaki herkes rakip. En son uyuyan kazanır.</p>'),
 ('m2', "<span class=\"tag\">1'E 1</span><h3>Yastık Düellosu</h3><p>Sadece sen ve rakibin. 3 raundu ilk alan kazanır.</p>"),
 ('m3', '<span class="tag">TAKIM YA DA TEK</span><h3>Bulut Arenası</h3><p>Bulutların üstünde uçan platformda rakiplerini aşağı uçur.</p>'),
 ('cta', '<h2>Yastığını kap,<br><em>odaya gir!</em></h2>'),
 ('as2', "<small>App Store'dan</small>Ücretsiz indir</span>"),
 ('gp2', "<small>Google Play'den</small>Ücretsiz indir</span>"),
]

L = {
'en': dict(logo='Pillow Brawl', dl='Free download', l1='Lights out.', l2='Pillow fight on!',
  hp='Call your friends into the room, grab a pillow and fight until everyone is asleep. Online, 5 players or 1v1.',
  as1=('Download on the','App Store'), gp1=('Get it on','Google Play'), hint='Scroll down ↓',
  h1=('5 players.','One bed.','Invite your friends or get matched with players from all over the world in seconds.'),
  h2=('Hit, dodge,','knock them out!',"Every hit fills your rival's sleep bar. When it's full, they fall asleep."),
  cnt=('In room','Awake'), alarm=('UH-OH,','MOM’S COMING!'), mom=('Everyone into bed!',"Get caught and you're out."),
  win=('BE THE LAST','ONE STANDING!','Collect trophies and climb the leagues.'),
  ch=('10 heroes,','10 super powers','Tap a hero to see their super power.'), mo=('Online modes','All online, with real players.'),
  m1=('5 PLAYERS','Last One Standing','Everyone on the bed is a rival. The last one awake wins.'),
  m2=('1V1','Pillow Duel','Just you and your rival. First to win 3 rounds wins.'),
  m3=('TEAMS OR SOLO','Cloud Arena','Knock your rivals off a floating platform above the clouds.'),
  cta=('Grab your pillow,','jump in!'), dl2='Free download', g=('Game guides','Not sure what to play with your friends? We have you covered.'),
  f=('Privacy','Terms','Contact')),
'de': dict(logo='Pillow Brawl', dl='Gratis laden', l1='Licht aus.', l2='Kissenschlacht!',
  hp='Hol deine Freunde in den Raum, schnapp dir ein Kissen und kämpfe, bis alle schlafen. Online, zu fünft oder 1 gegen 1.',
  as1=('Laden im','App Store'), gp1=('Jetzt bei','Google Play'), hint='Nach unten scrollen ↓',
  h1=('5 Spieler.','Ein Bett.','Lade Freunde ein oder spiel in Sekunden gegen Gegner aus aller Welt.'),
  h2=('Hauen, ausweichen,','einschläfern!','Jeder Treffer füllt die Schlafleiste deines Gegners. Ist sie voll, schläft er ein.'),
  cnt=('Im Raum','Wach'), alarm=('OH NEIN,','MAMA KOMMT!'), mom=('Alle ins Bett!','Wer erwischt wird, fliegt raus.'),
  win=('SEI DER','LETZTE, DER STEHT!','Sammle Pokale und steig in den Ligen auf.'),
  ch=('10 Helden,','10 Superkräfte','Tippe auf einen Helden, um seine Superkraft zu sehen.'), mo=('Online-Modi','Alle online, mit echten Spielern.'),
  m1=('5 SPIELER','Der Letzte steht','Alle auf dem Bett sind Gegner. Wer zuletzt wach ist, gewinnt.'),
  m2=('1 GEGEN 1','Kissenduell','Nur du und dein Gegner. Wer zuerst 3 Runden gewinnt, siegt.'),
  m3=('TEAM ODER SOLO','Wolkenarena','Stoß deine Gegner von einer schwebenden Plattform über den Wolken.'),
  cta=('Schnapp dein Kissen,','spring rein!'), dl2='Gratis laden', g=('Spiele-Ratgeber','Du weißt nicht, was du mit Freunden spielen sollst? Hier findest du Ideen.'),
  f=('Datenschutz','Nutzungsbedingungen','Kontakt')),
'es': dict(logo='Pillow Brawl', dl='Descarga gratis', l1='Luces fuera.', l2='¡Guerra de almohadas!',
  hp='Invita a tus amigos a la sala, agarra una almohada y pelea hasta que todos se duerman. Online, de 5 o 1 contra 1.',
  as1=('Descárgalo en','App Store'), gp1=('Disponible en','Google Play'), hint='Desliza hacia abajo ↓',
  h1=('5 jugadores.','Una cama.','Invita a tus amigos o juega en segundos contra rivales de todo el mundo.'),
  h2=('¡Golpea, esquiva','y a dormir!','Cada golpe llena la barra de sueño de tu rival. Cuando se llena, se queda dormido.'),
  cnt=('En la sala','Despiertos'), alarm=('¡AY NO,','VIENE MAMÁ!'), mom=('¡Todos a la cama!','Si te pillan, quedas fuera.'),
  win=('¡SÉ EL ÚLTIMO','EN PIE!','Gana trofeos y sube de liga.'),
  ch=('10 héroes,','10 superpoderes','Toca un héroe para ver su superpoder.'), mo=('Modos online','Todos online, con jugadores reales.'),
  m1=('5 JUGADORES','El último en pie','Todos en la cama son rivales. Gana el último despierto.'),
  m2=('1 CONTRA 1','Duelo de almohadas','Solo tú y tu rival. Gana quien se lleve 3 rondas.'),
  m3=('EQUIPOS O SOLO','Arena de nubes','Tira a tus rivales de una plataforma flotante sobre las nubes.'),
  cta=('¡Agarra tu almohada','y entra!'), dl2='Descarga gratis', g=('Guías de juegos','¿No sabes a qué jugar con tus amigos? Te damos ideas.'),
  f=('Privacidad','Términos','Contacto')),
'fr': dict(logo='Pillow Brawl', dl='Télécharger', l1='Extinction des feux.', l2='Bataille d’oreillers !',
  hp='Invite tes amis dans la salle, attrape un oreiller et bats-toi jusqu’à ce que tout le monde dorme. En ligne, à 5 ou en 1 contre 1.',
  as1=('Télécharger dans','l’App Store'), gp1=('Disponible sur','Google Play'), hint='Fais défiler ↓',
  h1=('5 joueurs.','Un seul lit.','Invite tes amis ou affronte en quelques secondes des joueurs du monde entier.'),
  h2=('Frappe, esquive,','endors-les !','Chaque coup remplit la barre de sommeil de ton rival. Quand elle est pleine, il s’endort.'),
  cnt=('Dans la salle','Debout'), alarm=('OH NON,','MAMAN ARRIVE !'), mom=('Tout le monde au lit !','Pris sur le fait, éliminé.'),
  win=('SOIS LE DERNIER','DEBOUT !','Gagne des trophées et grimpe dans les ligues.'),
  ch=('10 héros,','10 super-pouvoirs','Touche un héros pour voir son super-pouvoir.'), mo=('Modes en ligne','Tous en ligne, avec de vrais joueurs.'),
  m1=('5 JOUEURS','Le dernier debout','Tout le monde sur le lit est un rival. Le dernier éveillé gagne.'),
  m2=('1 CONTRE 1','Duel d’oreillers','Juste toi et ton rival. Le premier à 3 manches gagne.'),
  m3=('ÉQUIPES OU SOLO','Arène des nuages','Fais tomber tes rivaux d’une plateforme flottante au-dessus des nuages.'),
  cta=('Attrape ton oreiller,','entre dans la salle !'), dl2='Télécharger gratuitement', g=('Guides de jeux','Tu ne sais pas à quoi jouer avec tes amis ? On t’aide.'),
  f=('Confidentialité','Conditions','Contact')),
'pt': dict(logo='Pillow Brawl', dl='Baixar grátis', l1='Luzes apagadas.', l2='Guerra de travesseiros!',
  hp='Chame seus amigos para a sala, pegue um travesseiro e lute até todos dormirem. Online, com 5 jogadores ou 1 contra 1.',
  as1=('Baixar na','App Store'), gp1=('Disponível no','Google Play'), hint='Role para baixo ↓',
  h1=('5 jogadores.','Uma cama.','Convide seus amigos ou jogue em segundos contra rivais do mundo todo.'),
  h2=('Bata, desvie,','faça dormir!','Cada golpe enche a barra de sono do rival. Quando enche, ele cai no sono.'),
  cnt=('Na sala','Acordados'), alarm=('IH,','A MÃE TÁ VINDO!'), mom=('Todo mundo pra cama!','Quem for pego está fora.'),
  win=('SEJA O ÚLTIMO','DE PÉ!','Ganhe troféus e suba nas ligas.'),
  ch=('10 heróis,','10 superpoderes','Toque em um herói para ver o superpoder dele.'), mo=('Modos online','Todos online, com jogadores reais.'),
  m1=('5 JOGADORES','O último de pé','Todos na cama são rivais. Vence quem ficar acordado por último.'),
  m2=('1 CONTRA 1','Duelo de travesseiros','Só você e o rival. Vence quem ganhar 3 rodadas primeiro.'),
  m3=('EQUIPES OU SOLO','Arena das nuvens','Derrube seus rivais de uma plataforma flutuante acima das nuvens.'),
  cta=('Pegue seu travesseiro','e entre na sala!'), dl2='Baixar grátis', g=('Guias de jogos','Não sabe o que jogar com os amigos? A gente ajuda.'),
  f=('Privacidade','Termos','Contato')),
'it': dict(logo='Pillow Brawl', dl='Scarica gratis', l1='Luci spente.', l2='Battaglia di cuscini!',
  hp='Chiama gli amici nella stanza, prendi un cuscino e lotta finché tutti dormono. Online, in 5 o 1 contro 1.',
  as1=('Scarica su','App Store'), gp1=('Disponibile su','Google Play'), hint='Scorri verso il basso ↓',
  h1=('5 giocatori.','Un solo letto.','Invita gli amici o sfida in pochi secondi giocatori da tutto il mondo.'),
  h2=('Colpisci, schiva,','addormentali!','Ogni colpo riempie la barra del sonno del rivale. Quando è piena, si addormenta.'),
  cnt=('Nella stanza','Svegli'), alarm=('OH NO,','ARRIVA LA MAMMA!'), mom=('Tutti a letto!','Chi viene beccato è fuori.'),
  win=("SII L'ULTIMO",'IN PIEDI!','Raccogli trofei e scala le leghe.'),
  ch=('10 eroi,','10 superpoteri','Tocca un eroe per vedere il suo superpotere.'), mo=('Modalità online','Tutte online, con giocatori veri.'),
  m1=('5 GIOCATORI',"L'ultimo in piedi",'Tutti sul letto sono rivali. Vince chi resta sveglio per ultimo.'),
  m2=('1 CONTRO 1','Duello di cuscini','Solo tu e il tuo rivale. Vince chi vince per primo 3 round.'),
  m3=('SQUADRE O SOLO','Arena delle nuvole','Butta giù i rivali da una piattaforma sospesa sopra le nuvole.'),
  cta=('Prendi il cuscino','ed entra!'), dl2='Scarica gratis', g=('Guide ai giochi','Non sai a cosa giocare con gli amici? Ti aiutiamo noi.'),
  f=('Privacy','Termini','Contatti')),
'id': dict(logo='Pillow Brawl', dl='Unduh gratis', l1='Lampu padam.', l2='Perang bantal dimulai!',
  hp='Ajak temanmu ke ruangan, ambil bantal, dan bertarung sampai semua tertidur. Online, 5 pemain atau 1 lawan 1.',
  as1=('Unduh di','App Store'), gp1=('Dapatkan di','Google Play'), hint='Gulir ke bawah ↓',
  h1=('5 pemain.','Satu kasur.','Undang temanmu atau lawan pemain dari seluruh dunia dalam hitungan detik.'),
  h2=('Pukul, hindari,','bikin tidur!','Setiap pukulan mengisi bar tidur lawan. Kalau penuh, dia tertidur.'),
  cnt=('Di ruangan','Masih bangun'), alarm=('GAWAT,','IBU DATANG!'), mom=('Semua ke kasur!','Yang ketahuan, gugur.'),
  win=('JADILAH YANG','TERAKHIR BERDIRI!','Kumpulkan trofi dan naik liga.'),
  ch=('10 jagoan,','10 kekuatan super','Ketuk jagoan untuk melihat kekuatan supernya.'), mo=('Mode online','Semuanya online, dengan pemain sungguhan.'),
  m1=('5 PEMAIN','Terakhir Berdiri','Semua di kasur adalah lawan. Yang terakhir bangun menang.'),
  m2=('1 LAWAN 1','Duel Bantal','Hanya kamu dan lawanmu. Yang pertama menang 3 ronde jadi juara.'),
  m3=('TIM ATAU SOLO','Arena Awan','Jatuhkan lawan dari platform melayang di atas awan.'),
  cta=('Ambil bantalmu,','masuk ruangan!'), dl2='Unduh gratis', g=('Panduan game','Bingung mau main apa bareng teman? Kami bantu.'),
  f=('Privasi','Ketentuan','Kontak')),
'ja': dict(logo='Pillow Brawl', dl='無料ダウンロード', l1='消灯。', l2='枕投げスタート！',
  hp='友達を部屋に呼んで、枕をつかんで、みんなが眠るまでバトル。オンラインで5人対戦も1対1も。',
  as1=('App Storeから','ダウンロード'), gp1=('Google Playで','手に入れよう'), hint='下にスクロール ↓',
  h1=('5人で、','ひとつのベッド。','友達を招待するか、世界中のプレイヤーと数秒でマッチング。'),
  h2=('叩いて、よけて、','眠らせろ！','攻撃するたびに相手の眠りゲージがたまる。満タンになると眠ってしまう。'),
  cnt=('部屋に','起きている'), alarm=('やばい、','ママが来た！'), mom=('みんなベッドへ！','見つかったらアウト。'),
  win=('最後まで','立っていろ！','トロフィーを集めてリーグを駆け上がろう。'),
  ch=('10人のヒーロー、','10の必殺技','ヒーローをタップして必殺技を見よう。'), mo=('オンラインモード','すべて本物のプレイヤーとオンラインで。'),
  m1=('5人対戦','ラストスタンディング','ベッドの上は全員ライバル。最後まで起きていた人の勝ち。'),
  m2=('1対1','枕デュエル','あなたとライバルだけ。先に3ラウンド取った方の勝ち。'),
  m3=('チームでもソロでも','クラウドアリーナ','雲の上に浮かぶステージからライバルを吹き飛ばせ。'),
  cta=('枕を持って、','部屋に入ろう！'), dl2='無料ダウンロード', g=('ゲームガイド','友達と何で遊ぶか迷ったら、ここをチェック。'),
  f=('プライバシー','利用規約','お問い合わせ')),
}

LANGNAMES = [('','English'),('tr','Türkçe'),('de','Deutsch'),('es','Español'),('fr','Français'),('pt','Português'),('it','Italiano'),('id','Indonesia'),('ja','日本語')]

# hero data from the old English page (has all 9 languages)
src_heroes = open('/tmp/old_en.html' if os.path.exists('/tmp/old_en.html') else 'index.html', encoding='utf-8').read()
m = re.search(r'const HEROES=(\[.*?\]);', src_heroes)
HEROES = json.loads(m.group(1)) if m else None

def seo_head(path):
    old = open(path, encoding='utf-8').read()
    head = old[:old.index('</head>')]
    keep = []
    for pat in [r'<title>.*?</title>', r'<meta name="description"[^>]*>', r'<link rel="canonical"[^>]*>', r'<link rel="alternate"[^>]*>',
                r'<meta name="robots"[^>]*>', r'<meta name="theme-color"[^>]*>', r'<meta property="og:[^>]*>', r'<meta name="twitter:[^>]*>',
                r'<script type="application/ld\+json">.*?</script>']:
        keep += re.findall(pat, head, re.S)
    s = '\n'.join(keep)
    s += '\n<link rel="icon" href="/img/icon.jpg">\n<link rel="apple-touch-icon" href="/img/icon.jpg">'
    return s

def guides(l):
    out = []
    for d in sorted(glob.glob(f'{"en" if l=="en" else l}/*/index.html')):
        t = open(d, encoding='utf-8').read()
        ti = re.search(r'<title>(.*?)</title>', t, re.S).group(1)
        ti = html.unescape(re.split(r' [—|–-] |: |：', ti)[0]).strip()
        de = re.search(r'<meta name="description" content="([^"]*)"', t)
        de = html.unescape(de.group(1)) if de else ''
        if len(de) > 90: de = de[:88].rsplit(' ', 1)[0] + '…' if l != 'ja' else de[:60] + '…'
        out.append(('/' + d[:-len('index.html')], ti, de))
    return out

ICONS = ['👫','🌐','🎉','📱','🛏️','⭐']

def build(l):
    T = L[l]
    s = tpl
    def rep(key, new):
        nonlocal s
        old = dict(TR)[key]
        assert old in s, (l, key)
        s = s.replace(old, new, 1)
    rep('lang', f'<html lang="{l}">')
    rep('logo', f'<img src="/img/icon.jpg" alt="">{T["logo"]}</a>')
    rep('dl', f'>{T["dl"]}</a>\n</div>')
    rep('l1', f'<span class="l1">{T["l1"]}</span>')
    rep('l2', f'<span class="l2">{T["l2"]}</span>')
    rep('hp', f'<p>{T["hp"]}</p>')
    rep('as1', f'<small>{T["as1"][0]}</small>{T["as1"][1]}</span>')
    rep('gp1', f'<small>{T["gp1"][0]}</small>{T["gp1"][1]}</span>')
    rep('hint', f'<div class="hint">{T["hint"]}</div>')
    rep('h1', f'<h2>{T["h1"][0]}<br><em>{T["h1"][1]}</em></h2><p>{T["h1"][2]}</p>')
    rep('h2', f'<h2>{T["h2"][0]}<br><em>{T["h2"][1]}</em></h2><p>{T["h2"][2]}</p>')
    rep('cnt0', f'<span id="cntl">{T["cnt"][0]}</span>')
    rep('alarm', f'<div class="big">{T["alarm"][0]}<br>{T["alarm"][1]}</div>')
    rep('mom', f'{T["mom"][0]} <b>{T["mom"][1]}</b>')
    rep('win', f'<h2>{T["win"][0]}<br>{T["win"][1]}</h2><p>{T["win"][2]}</p>')
    rep('ch', f'<h2>{T["ch"][0]}<br>{T["ch"][1]}</h2>\n  <p class="sub">{T["ch"][2]}</p>')
    rep('mo', f'<h2>{T["mo"][0]}</h2>\n  <p class="sub">{T["mo"][1]}</p>')
    for k in ('m1','m2','m3'):
        rep(k, f'<span class="tag">{T[k][0]}</span><h3>{T[k][1]}</h3><p>{T[k][2]}</p>')
    rep('cta', f'<h2>{T["cta"][0]}<br><em>{T["cta"][1]}</em></h2>')
    rep('as2', f'<small>{T["as1"][0]}</small>{T["as1"][1]}</span>')
    rep('gp2', f'<small>{T["gp1"][0]}</small>{T["gp1"][1]}</span>')
    # JS counter label + hero data
    s = s.replace("$('cntl').textContent=fight>0?'Ayakta':'Odada';", f"$('cntl').textContent=fight>0?{json.dumps(T['cnt'][1])}:{json.dumps(T['cnt'][0])};")
    i = LANGS.index(l)
    order = ['dino','gececi','bigudi','robo','dede','kabus','uyurgezer','pamuk','ninja','astro']
    hm = {h['f']: h for h in HEROES}
    arr = [[f, (hm[f]['nj'] if l == 'ja' and hm[f].get('nj') else hm[f]['n']), hm[f]['c'], hm[f]['t'][i], hm[f]['p'][i]] for f in order]
    s = re.sub(r'const H=\[\[.*?\]\];', 'const H=' + json.dumps(arr, ensure_ascii=False) + ';', s, count=1, flags=re.S)
    # SEO head
    page = 'index.html' if l == 'en' else f'{l}/index.html'
    head_html = seo_head('/tmp/old_' + l + '.html')
    s = re.sub(r'<title>.*?<link rel="apple-touch-icon" href="/img/icon.jpg">', lambda _: head_html, s, count=1, flags=re.S)
    # guides
    gl = guides(l)
    gsec = f'<section class="sec" id="rehberler">\n  <h2>{T["g"][0]}</h2>\n  <p class="sub">{T["g"][1]}</p>\n  <div class="gc">\n'
    for k, (u, ti, de) in enumerate(gl):
        gsec += f'    <a href="{u}"><span class="ic">{ICONS[k % len(ICONS)]}</span><span><b>{html.escape(ti)}</b><small>{html.escape(de)}</small></span></a>\n'
    gsec += '  </div>\n</section>\n'
    s = re.sub(r'<section class="sec" id="rehberler">.*?</section>\n', lambda _: gsec, s, count=1, flags=re.S)
    # footer
    langs = ''.join(f'<a href="/{c+"/" if c else ""}">{n}</a>' for c, n in LANGNAMES if c != (l if l != 'en' else ''))
    foot = f'''<div class="foot">
  <div><a href="https://www.instagram.com/pillowbrawlgame" target="_blank" rel="noopener">Instagram @pillowbrawlgame</a></div>
  <div class="fl"><a href="/privacy.html">{T["f"][0]}</a><a href="/terms.html">{T["f"][1]}</a><a href="mailto:benburkiniz@gmail.com">{T["f"][2]}</a></div>
  <div class="fl lang">{langs}</div>
  <div style="margin-top:10px">© 2026 Pillow Brawl</div>
</div>'''
    s = re.sub(r'<div class="foot">.*?\n</div>\n', lambda _: foot + '\n', s, count=1, flags=re.S)
    s = s.replace('<a class="logo" href="/tr/">', f'<a class="logo" href="/{"" if l=="en" else l+"/"}">')
    open(page, 'w', encoding='utf-8').write(s)
    return page

if __name__ == '__main__':
    import shutil
    for l in L:
        page = 'index.html' if l == 'en' else f'{l}/index.html'
        if not os.path.exists('/tmp/old_' + l + '.html'):
            shutil.copy(page, '/tmp/old_' + l + '.html')
    for l in L:
        print(build(l))
