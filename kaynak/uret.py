#!/usr/bin/env python3
"""Viscora Games sitesini uretir:  python kaynak/uret.py
Metinler, baglantilar, CV ve wiki bu dosyada. Cikti bir ust klasore yazilir."""
import html, json, os, re, shutil, sys
K = os.path.dirname(os.path.abspath(__file__)); S = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(K)
SITE = 'https://viscoragame.com'
INSTA, TIKTOK, YOUTUBE = 'https://www.instagram.com/viscora_games/', 'https://www.tiktok.com/@viscora_games', 'https://www.youtube.com/@viscora_games'
GITHUB, PLAY_DEV = 'https://github.com/Viscora-Game', 'https://play.google.com/store/apps/dev?id=5656382228588702142'
APPLE_DEV = 'https://apps.apple.com/us/developer/hamza-eren-karkin/id6839130891'
TEST_GRUP, TEST_KAYIT, TEST_INDIR = 'https://groups.google.com/g/oldrose-town-test', 'https://play.google.com/apps/testing/com.oldrosetown.game', 'https://play.google.com/store/apps/details?id=com.oldrosetown.game'  # Android kapali testi
TEST_HEDIYE = True  # ilk 50 test oyuncusuna bisiklet: hediyeli surum Android'de yayinlaninca True yap, 50 olunca False
PLAY_ACIK = True  # Oldrose 29.12.2026'da Google Play'de herkese acildi
LINKEDIN = 'https://www.linkedin.com/in/hamza-kark%C4%B1n-286062334/'
MAIL = 'viscoragames@gmail.com'  # studyo adresi, CV sayfasinda da bu gorunur

# Magaza baglantilari. Bos olan dugme gorunmez.
MAGAZA = {
  'oldrose-town': dict(ios='https://apps.apple.com/app/oldrose-town/id6846882710', play=TEST_INDIR if PLAY_ACIK else ''),
  'maze-of-fear': dict(ios='', play='https://play.google.com/store/apps/details?id=com.mazeoffear.game'),
  'hata-404':     dict(ios='', play=''),
  'crown-of-ash': dict(ios='', play=''),
}

CV = dict(ad='Hamza Eren Karkın',
  tr=dict(unvan='Oyun geliştiricisi, yazılım mühendisliği öğrencisi', ozet='Viscora Games adıyla mobil oyunlar tasarlıyor, yazıyor ve yayınlıyorum. Oyunlarımı çoğunlukla hazır motor kullanmadan, JavaScript ve HTML5 Canvas ile sıfırdan kuruyorum.',
    deneyim=[('2025 – bugün','Viscora Games, kurucu ve tek geliştirici. App Store ve Google Play’de oyun yayınlıyorum; tasarım, kod, test, mağaza yayını, güncelleme ve tanıtımın hepsini ben yürütüyorum.')],
    egitim=[('2023 – bugün','Bandırma Onyedi Eylül Üniversitesi, Yazılım Mühendisliği, 3. sınıf'),('2019 – 2023','Pendik Anadolu Lisesi, sayısal')],
    beceri=[('Diller','JavaScript, TypeScript, Python, C#'),('Oyun','HTML5 Canvas, Three.js, WebGL, Unity'),('Web','React, Vite, Tailwind, FastAPI, MongoDB, Firebase'),('Mobil','Capacitor, App Store ve Google Play yayını, AdMob'),('Araçlar','Git, Blender, Photoshop, yapay zekâ destekli geliştirme')], dil=[('İngilizce','B2, sertifikalı')]),
  en=dict(unvan='Game developer and software engineering student', ozet='I design, code and publish mobile games as Viscora Games. I build most of them from scratch in JavaScript and HTML5 Canvas, without an off-the-shelf engine.',
    deneyim=[('2025 – present','Viscora Games, founder and sole developer. I publish games on the App Store and Google Play and handle design, code, testing, store releases, updates and promotion myself.')],
    egitim=[('2023 – present','Bandırma Onyedi Eylül University, Software Engineering, third year'),('2019 – 2023','Pendik Anatolian High School, science and mathematics')],
    beceri=[('Languages','JavaScript, TypeScript, Python, C#'),('Games','HTML5 Canvas, Three.js, WebGL, Unity'),('Web','React, Vite, Tailwind, FastAPI, MongoDB, Firebase'),('Mobile','Capacitor, App Store and Google Play releases, AdMob'),('Tools','Git, Blender, Photoshop, AI-assisted development')], dil=[('English','B2, certified')]),
  # is: oyun, tr aciklama, en aciklama, teknolojiler
  isler=[
   ('oldrose-town','Motor kullanmadan yazılmış çiftlik ve hikâye oyunu: 29 mekân, 21 bölümlük hikâye, mevsimler ve ekonomi. 6 dil destekliyor, internetsiz çalışıyor.','A farming and story game written without an engine: 29 places, a 21-chapter story, seasons and an economy. Supports 6 languages and runs offline.','JavaScript, HTML5 Canvas, Capacitor, iOS' + (', Android' if PLAY_ACIK else '')),
   ('maze-of-fear','Birinci şahıs korku oyunu. Rastgele kurulan labirentler, gerçek zamanlı fener ışığı ve gölge, oyuncuların doğrudan bağlandığı co-op ve mesafeye göre kısılan sesli sohbet.','A first-person horror game with randomly built mazes, real-time flashlight and shadows, peer-to-peer co-op and voice chat that fades with distance.','JavaScript, Three.js, WebGL, WebRTC, Android'),
   ('hata-404','Kule savunması. Her harita bir graf, düşman yolları Dijkstra ile hesaplanıyor. Grafikler kodla çiziliyor, ses efektleri çalışma anında üretiliyor.','Tower defense where every map is a graph and enemy routes come from Dijkstra’s algorithm. Graphics are drawn in code and sound effects are synthesized at runtime.','JavaScript, HTML5 Canvas, WebAudio, Android'),
   ('crown-of-ash','200 bölümlük idle RPG. Oyun kuralları çizimden ayrı yazıldı; otomatik testler savaşları arayüzsüz oynatıp zorluk dengesini ölçüyor.','An idle RPG with 200 stages. The rules are kept separate from the rendering, so automated tests can play the battles without a screen and measure the balance.','JavaScript, HTML5 Canvas, Node.js, Android')],
  digeris=[('Gooz Climb','https://apps.apple.com/app/gooz-climb-pull-launch/id6839130889','Sapan fiziğiyle tırmanılan arcade oyunu. İki oyun modu için ayrı çevrim içi skor tablosu var.','An arcade climber built on slingshot physics, with a separate online leaderboard for each of its two modes.','JavaScript, HTML5 Canvas, MongoDB, Capacitor, iOS',"App Store'da",'On the App Store'),
   ('Eşle Gitsin! 3D','https://play.google.com/store/apps/details?id=com.viscoragame.eslegitsin3d','Kart eşleme oyunu, çevrim içi skor tablosuyla.','A card-matching game with an online leaderboard.','JavaScript, MongoDB, AdMob, Android',"Google Play'de",'On Google Play')])

O = {
'oldrose-town': dict(ad='Oldrose Town', logo='oldrose-logo.webp', arka='oldrose-ada.webp', yt=dict(tr='55dumhNYt6M', en='55dumhNYt6M'), afis='oldrose-meydan.webp',
  kareler=['oldrose-kis-meydan','oldrose-gece-fkoy','oldrose-guz-ciftlik','oldrose-sehir','oldrose-hasat','oldrose-ahir'], gizlilik='https://viscora-game.github.io/OldRose-Town---Cozy-2D-/gizlilik.html',
  tr=dict(durum="App Store ve Google Play'de yayında" if PLAY_ACIK else "App Store'da yayında, Android'de test aşamasında", ozet='Solan pembe çınarın sırrını çöz, çiftliğini kur, köylülerle dost ol. Rahat tempolu, piksel bir çiftlik ve hikâye oyunu.',
    alt=['Kışın köy meydanı','Gece Martı Köyü','Sonbaharda çiftlik','Şehir ve pembe otobüs','Ekin tarlası ve gölet','Hayvan çiftliği: inekler ve tavuklar'],
    oz=[('Ek, sula, topla','Havuçtan karpuza 17 ürün yetiştir, hayvanlarını büyüt, çiftliğini ve evini dilediğin gibi döşe.'),
        ('Köyün hikâyesi','Gül Nine, Rüstem Usta, Selma Kaptan ve diğerleri. Her birinin kendi derdi, kendi hikâyesi var.'),
        ('Gezilecek 29 yer','Orman, sahil, maden, Martı Köyü, Fener Burnu. Pembe otobüse binip şehre de inebilirsin.'),
        ('Dört mevsim','Kar yağınca köy değişir, ekilecek ürünler de değişir. Şenlikleri kaçırma.'),
        ('Oyun Evi','Yorulunca langırt, tavla, dart ya da atari oyna.'),
        ('Acele yok','İnternetsiz oynanır. Kaybetmek de yok, geri sayım da.')],
    tek=[('Tür','Çiftlik, hikâye'),('Platform','iPhone (iOS 16 ve üstü), Android (8.0 ve üstü)' if PLAY_ACIK else 'iPhone (iOS 16 ve üstü). Android yakında.'),('Fiyat','Ücretsiz, reklam içerir'),('Motor','Hazır motor kullanılmadı. HTML5 Canvas üstüne JavaScript ile yazıldı, telefona Capacitor ile paketlendi.'),('Görünüm','2D piksel çizim, oyuna özel 7 piksellik yazı tipi'),('Diller','Türkçe, İngilizce, İspanyolca, Portekizce, Almanca, Fransızca'),('Bağlantı','İnternetsiz oynanır')]),
  en=dict(durum='Out on the App Store and Google Play' if PLAY_ACIK else 'Out on the App Store, in testing on Android', ozet='Find out why the pink sycamore is fading, build your farm and befriend the villagers. An easygoing pixel farming and story game.',
    alt=['The village square in winter','Gull Village at night','The farm in autumn','The city and the pink bus','The crop field and pond','The Animal Barn with cows and chickens'],
    oz=[('Plant, water, harvest','Grow 17 crops from carrots to watermelons, raise animals, and furnish your farm and home your way.'),
        ('A village of stories','Granny Rose, Captain Selma and the rest each have their own worries and their own story.'),
        ('29 places to explore','A forest, a beach, a mine, Gull Village and Lighthouse Cape. Take the pink bus into the city, too.'),
        ('Four seasons','Snow changes the village, and it changes what you can plant. Don’t miss the festivals.'),
        ('The Game House','Take a break with foosball, backgammon, darts or an arcade machine.'),
        ('No rush','It plays offline. You can’t lose, and nothing counts down.')],
    tek=[('Genre','Farming, story'),('Platforms','iPhone (iOS 16 or later), Android (8.0 or later)' if PLAY_ACIK else 'iPhone (iOS 16 or later). Android is coming.'),('Price','Free, with ads'),('Engine','No off-the-shelf engine. Written in JavaScript on HTML5 Canvas and packaged for phones with Capacitor.'),('Look','2D pixel art with a custom 7-pixel typeface'),('Languages','Turkish, English, Spanish, Portuguese, German, French'),('Connection','Plays offline')]),
  emek=dict(tr='Görseller: Assets from Bloomseed by <a href="https://cocophany.itch.io/bloomseed">Cocophany</a>. Mağara: Khwangwala. Ekinler: josehzz (CC0).', en='Art: Assets from Bloomseed by <a href="https://cocophany.itch.io/bloomseed">Cocophany</a>. Cave: Khwangwala. Crops: josehzz (CC0).')),

'maze-of-fear': dict(ad='Maze of Fear 3D', arka='maze-kapak.webp', yt=dict(tr='S3Xcz3EwWjE', en='Exeo5Ebk4JQ'), afis='maze-pembe.webp',
  kareler=['maze-golge.webp','maze-ay.webp','maze-wendigo.webp','maze-kapi.webp'], gizlilik='https://viscora-game.github.io/Maze-of-Fear/privacy-policy.html',
  tr=dict(durum="Google Play'de", ozet='Harita yok. Hafıza yok. Sadece sönmekte olan bir ışık. Fenerinin pili bitmeden labirentin çıkışını bul.',
    alt=['Fener ışığında Gölge Canavarı','Labirentin üstünde kanlı ay','Fenerin ucunda Boynuzlu Wendigo','Çıkış kapısı'],
    oz=[('Gölge Canavarı','Karanlıkta saklanır. Fenerini üzerinde tut, ışıkta yanıp yok olsun.'),('Kör Avcı','Seni göremez ama duyar. Işık işe yaramaz. Sessiz kal.'),('Boynuzlu Wendigo','Derin mahzenlerde uyur. Daha hızlı, daha ağır, yakması daha zor.'),
        ('20 seviye','Ay ışıklı harabelerden derin mahzenlere iniyorsun. Labirent rastgele kuruluyor.'),('Arkadaşınla gir','Çevrim içi co-op var. Sesli sohbet mesafeye göre kısılıyor, uzaklaşınca duyamazsın.'),('Labirentin sakinleri','Seslendirilmiş karakterlerle konuş, tüccardan pil ve halat al. Her sandığı açma.')],
    tek=[('Tür','Birinci şahıs korku, labirent'),('Platform','Android'),('Motor','Three.js (WebGL) ve JavaScript'),('Görünüm','PlayStation 1 dönemi tarzı düşük poligon, gerçek zamanlı fener ışığı ve gölge'),('Çok oyunculu','WebRTC ile doğrudan oyuncudan oyuncuya bağlantı'),('Fiyat','Ücretsiz, reklam içerir'),('Diller','Türkçe, İngilizce'),('Yaş','16+')]),
  en=dict(durum='On Google Play', ozet='No map. No memory. Only a dying light. Find the way out of the maze before your flashlight runs dry.',
    alt=['The Shadow Wraith caught in the flashlight','A blood moon above the maze','The Antlered Wendigo at the end of the beam','The exit door'],
    oz=[('Shadow Wraith','It hides in the dark. Keep your beam on it and it burns away.'),('Blind Stalker','It can’t see you, but it can hear you. Light does nothing. Stay silent.'),('Antlered Wendigo','It sleeps in the deep crypts. Faster, heavier, harder to burn.'),
        ('20 levels','You go down from moonlit ruins to deep crypts, and the maze is randomly built.'),('Bring a friend','Online co-op with voice chat that fades with distance. Wander off and you lose each other.'),('Souls in the maze','Talk to voiced characters and buy batteries and rope from the merchant. Don’t open every chest.')],
    tek=[('Genre','First-person horror, maze'),('Platform','Android'),('Engine','Three.js (WebGL) and JavaScript'),('Look','PlayStation 1-era low poly with real-time flashlight and shadows'),('Multiplayer','Direct player-to-player connection over WebRTC'),('Price','Free, with ads'),('Languages','English, Turkish'),('Age','16+')]),
  emek=dict(tr='CC BY 4.0 lisanslı 3B modeller: “Terrifying Hooded Horror Woman” tyajik, “PSX Snatcher” Phu.99, “The Human-Deer” ceeleste, “Old wooden Door” Ellie3D, “Ivy” dangry, “Gate_01” Blulike1969, “Torch” ve “Skull” bumstrum, “Ferns lowpoly model” adam127, “Old Well with Hanging Bucket” glowbox3d, “Stone Altar” TheoClarke (Sketchfab, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). Dokular: Poly Haven (CC0).', en='3D models under CC BY 4.0: “Terrifying Hooded Horror Woman” tyajik, “PSX Snatcher” Phu.99, “The Human-Deer” ceeleste, “Old wooden Door” Ellie3D, “Ivy” dangry, “Gate_01” Blulike1969, “Torch” and “Skull” bumstrum, “Ferns lowpoly model” adam127, “Old Well with Hanging Bucket” glowbox3d, “Stone Altar” TheoClarke (Sketchfab, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). Textures: Poly Haven (CC0).')),

'hata-404': dict(ad='Hata 404', arka='hata-kapak.webp', yt=dict(tr='lik4bJo2LyY', en='TYWeTGEYH-w'), afis='hata-savas-{l}.webp',
  kareler=['hata-patron','hata-anakart','hata-agac','hata-savas'], gizlilik='https://viscora-game.github.io/Hata-404-Tower-Defense-/privacy.html',
  tr=dict(durum="Google Play'de yakında", ozet='Sistemin saldırı altında. USB bellekten işlemciye kadar gerçek donanım parçalarının içinde kulelerini kur, virüsleri çekirdeğe ulaşmadan durdur.',
    alt=['Ekran kartında patron savaşı','Anakart haritası ve bölümler','Yetenek ağacı','Ağ kartında savunma'],
    oz=[('11 savunma','Tarayıcı, Avcı Ajan, Güvenlik Duvarı, Karantina, Manyetik Ray. Her birinin görevi ayrı, görünüşü de seviyeyle değişiyor.'),('17 tehdit','Görünmez casuslar, bölünen botnetler, zırhlı rootkitler. Fidye yazılımı ise patron olarak geliyor.'),('33 bölüm','İki anakart, 11 donanım parçası. Bitince sonu olmayan Stres Testi açılıyor.'),
        ('Bayt ve RAM','Kuleler Bayt’la kurulur ama RAM harcar. Bellek dolarsa sistem ağırlaşır.'),('Hız aşırt','Savaşın ortasında bir kuleye dokunup hızını aşırt. Sıkışınca Tam Tarama’yı ateşle.'),('Dallanan ağaçlar','9 kademeli yetenek ve bellek ağaçlarıyla kendi savunmanı kur.')],
    tek=[('Tür','Kule savunması, strateji'),('Platform','Android'),('Motor','Hazır motor kullanılmadı. HTML5 Canvas ve JavaScript.'),('Görünüm','Devre kartları, parçalar ve düşmanlar kodla çiziliyor'),('Ses','Efektler dosyadan çalınmıyor, WebAudio ile o anda üretiliyor'),('Düşman yolları','Her harita bir graf. Yollar Dijkstra algoritmasıyla hesaplanıyor.'),('Diller','Türkçe, İngilizce'),('Bağlantı','İnternetsiz oynanır')]),
  en=dict(durum='Coming to Google Play', ozet='Your system is under attack. Build towers inside real computer parts, from a USB stick to the CPU, and stop the viruses before they reach the core.',
    alt=['A boss fight on the graphics card','The motherboard map and its stages','The skill tree','Defending the network card'],
    oz=[('11 defenses','Scanner, Hunter Agent, Firewall, Quarantine, Magnetic Rail. Each has its own job and changes its look as it levels up.'),('17 threats','Invisible spyware, splitting botnets, armored rootkits. Ransomware shows up as a boss.'),('33 stages','Two motherboards, 11 hardware parts. After that, the endless Stress Test opens.'),
        ('Bytes and RAM','Towers cost Bytes to build and RAM to run. Fill the memory and the system slows down.'),('Overclock','Tap a tower mid-battle to overclock it. In a tight spot, fire the Full Scan.'),('Branching trees','Shape your own defense with nine-tier skill and memory trees.')],
    tek=[('Genre','Tower defense, strategy'),('Platform','Android'),('Engine','No off-the-shelf engine. HTML5 Canvas and JavaScript.'),('Look','Circuit boards, parts and enemies are drawn in code'),('Sound','Effects aren’t played from files, they are synthesized live with WebAudio'),('Enemy paths','Every map is a graph, and routes are computed with Dijkstra’s algorithm.'),('Languages','Turkish, English'),('Connection','Plays offline')]),
  emek={}),

'crown-of-ash': dict(ad='Crown of Ash', arka='crown-kapak.webp', kucuk='crown-kucuk.webp', mp4='crown-oynanis.mp4', afis='crown-boss-{l}.webp',
  kareler=['crown-savas','crown-harita','crown-ekip','crown-dizilim'], gizlilik='https://viscora-game.github.io/K-l-Tac-/gizlilik.html',
  tr=dict(durum="Google Play'de yakında", ozet='Taç yandı, krallık küle döndü. Ekibini kur, karolara diz, 200 bölümlük piksel haritada kül olmuş tacın izini sür.',
    alt=['Mavi Yarık’ta savaş','Bölge haritası','Ekip ekranı','Savaş öncesi dizilim'],
    oz=[('Savaşı sen kurarsın','Ekibin kendi kendine dövüşür. Kimin öne geçeceğine ve büyük yeteneğin ne zaman patlayacağına sen karar verirsin.'),('20 bölge, 200 bölüm','Buzda yavaşlar, lavda can kaybedersin. Her bölge savaşın kuralını değiştirir.'),('20 dev boss','Yeri işaretlediğinde kaç, hazırlanırken vur ve hamlesini boz.'),
        ('24 yoldaş','Sekiz ırktan kendi kahramanını yarat. Yol boyunca yenileri katılır, sahaya altısı çıkar.'),('Eşya birleştir','Aynı eşyadan üç tane, bir üst nadirlik demek. En üstü Efsanevi.'),('Sonsuz nöbet','Sen yokken de ekibin altın ve tecrübe toplar.')],
    tek=[('Tür','Idle RPG, strateji'),('Platform','Android'),('Motor','Hazır motor ve dış kütüphane kullanılmadı. HTML5 Canvas ve JavaScript.'),('Görünüm','Yandan görünümlü piksel çizim'),('Denge','Bölümlerin zorluğu, oyunu baştan sona oynayan otomatik testlerle ölçülüyor'),('Fiyat','Ücretsiz olacak'),('Diller','Türkçe, İngilizce'),('Bağlantı','İlk açılıştan sonra internetsiz oynanır')]),
  en=dict(durum='Coming to Google Play', ozet='The crown burned and the kingdom turned to ash. Build a party, set the board and follow the burnt crown across 200 pixel stages.',
    alt=['A battle in the ice','The region map','The party screen','Placing the party before a battle'],
    oz=[('You set the battle','Your party fights on its own. You decide who stands in front and when an ultimate goes off.'),('20 regions, 200 stages','Ice slows you, lava burns you. Every region changes the rules of the fight.'),('20 giant bosses','Run when they mark the ground, strike while they wind up and break the attack.'),
        ('24 companions','Create your own hero from eight races. More join along the way, and six take the field.'),('Merge gear','Three of the same item make one of the next rarity, all the way to Legendary.'),('Endless watch','Your party gathers gold and experience while you are away.')],
    tek=[('Genre','Idle RPG, strategy'),('Platform','Android'),('Engine','No off-the-shelf engine or outside libraries. HTML5 Canvas and JavaScript.'),('Look','Side-view pixel art'),('Balance','Stage difficulty is measured by automated tests that play the game from start to finish'),('Price','Will be free'),('Languages','Turkish, English'),('Connection','Plays offline after the first launch')]),
  emek={}),
}

# --- Wiki verisi: oyunun 261 numarali paketinden (26 Aralik 2026) cikarildi.
# ad: (tr, en)
ESYA = 'havuc domates misir salgam cilek patlican aycicegi patates salatalik bugday gul pirinc kahve ananas lale uzum karpuz yumurta sut balik altin odun tas kristal kabuk ekmek yun oyumurta komur demir altintas elmas corba recel mekmek bugulama borek un kurabiye kuymak'.split()
AD = dict(havuc=('Havuç','Carrot'), domates=('Domates','Tomato'), misir=('Mısır','Corn'), salgam=('Şalgam','Turnip'), cilek=('Çilek','Strawberry'), patlican=('Patlıcan','Eggplant'), aycicegi=('Ayçiçeği','Sunflower'), patates=('Patates','Potato'), salatalik=('Salatalık','Cucumber'), bugday=('Buğday','Wheat'), gul=('Gül','Rose'), pirinc=('Pirinç','Rice'), kahve=('Kahve','Coffee'), ananas=('Ananas','Pineapple'), lale=('Mor lale','Purple tulip'), uzum=('Üzüm','Grapes'), karpuz=('Karpuz','Watermelon'),
  yumurta=('Yumurta','Egg'), sut=('Süt','Milk'), balik=('Balık','Fish'), altin=('Altın balık','Goldfish'), odun=('Odun','Wood'), tas=('Taş','Stone'), kristal=('Kristal','Crystal'), kabuk=('Deniz kabuğu','Seashell'), ekmek=('Ekmek','Bread'), yun=('Yün','Wool'), oyumurta=('Ördek yumurtası','Duck egg'), komur=('Kömür','Coal'), demir=('Demir','Iron'), altintas=('Altın taşı','Gold ore'), elmas=('Elmas','Diamond'),
  corba=('Çorba','Soup'), recel=('Reçel','Jam'), mekmek=('Mısır ekmeği','Cornbread'), bugulama=('Buğulama','Steamed fish'), borek=('Börek','Borek'), un=('Mısır unu','Cornmeal'), kurabiye=('Mısır kurabiyesi','Corn cookies'), kuymak=('Kuymak','Kuymak'), tursu=('Turşu','Pickles'), peynir=('Peynir','Cheese'))
MEVSIM = [('Bahar','Spring'), ('Yaz','Summer'), ('Sonbahar','Autumn'), ('Kış','Winter')]
# ekin: mevsimler, tohum fiyati, satis, buyume saniyesi, tohumu acma bedeli (-1: Yusuf'un bahcesi)
EKIN = [('havuc',[0,2,3],0,9,240,0),('domates',[0,1],3,26,450,40),('salatalik',[0,1],4,30,450,80),('salgam',[0,2,3],5,42,600,100),('patates',[0,2,3],7,55,900,130),('misir',[1,2],8,62,900,150),('bugday',[1,2],6,54,900,200),('cilek',[0,1],12,88,1200,300),('gul',[0,1],14,94,1200,500),('patlican',[1,2],18,150,1800,600),('pirinc',[1,2],16,142,1800,800),('aycicegi',[1],30,250,3000,1200),('kahve',[],24,210,2400,1500),('ananas',[],36,286,3000,2500),('lale',[0],20,275,2400,-1),('uzum',[2],26,338,2700,-1),('karpuz',[1],40,475,3000,-1)]
HAYVAN = [(('Tavuk','Chicken'),'yumurta',90,220,4),(('Ördek','Duck'),'oyumurta',75,265,6),(('Koyun','Sheep'),'yun',135,441,4),(('İnek','Cow'),'sut',179,353,3)]
# koylu: ad, yer, en sevdigi, begendigi, dogum gunu (mevsim, gun), bes kalp hediyesi
KOYLU = [(('Gül Nine','Granny Rose'),('Köy meydanı','Village square'),['cilek','kurabiye'],['sut','havuc','borek'],(0,4),('400 altın','400 coins')),
 (('Ayşe','Ayse'),('Köy meydanı, çiftlik','Village square, farm'),['aycicegi'],['cilek','yumurta','recel'],(1,2),('Çiçek tacı','Flower crown')),
 (('Kemal','Kemal'),('Çiftlik, köy meydanı','Farm, village square'),['altin','bugulama'],['balik','misir','kuymak'],(2,4),('Hasır şapka','Straw hat')),
 (('Defne','Defne'),('Köy meydanı, çiftlik','Village square, farm'),['yun','borek'],['cilek','domates'],(3,9),('Kazak','Sweater')),
 (('Can','Jan'),('Çiftlik, köy meydanı','Farm, village square'),['kristal','recel','kurabiye'],['cilek','oyumurta'],(1,9),('6 kristal','6 crystals')),
 (('Zeynep','Zeynep'),('Hayvan çiftliği','Animal farm'),['sut'],['misir','havuc','corba'],(2,9),('12 süt','12 milk')),
 (('İdris','Idris'),('Orman','Forest'),['patlican','corba'],['yumurta','tas','kuymak'],(3,2),('50 odun','50 wood')),
 (('Mert','Mert'),('Çiftlik','Farm'),['misir'],['patlican','salgam','mekmek'],(0,2),('5 ayçiçeği','5 sunflowers')),
 (('Elif','Elif'),('Hayvan çiftliği','Animal farm'),['oyumurta','mekmek'],['yun','sut'],(0,9),('10 yün','10 wool')),
 (('Rüstem Usta','Master Rustem'),('Demirci yolu','Blacksmith Road'),['altintas'],['komur','demir','corba'],(1,4),('3 elmas','3 diamonds'))]
# komsu: ad, yer, kisa tanitim (sira assets/img/koylu-2.png ile ayni)
KOMSU = [(('Selma Kaptan', 'Captain Selma'), ('Sahil', 'Beach'), ('Sahilin kaptanı. Martısı ekmeğini sayar, sandalı hep sıkı bağlıdır.', 'The captain on the beach, with a seagull that counts her bread.')),
 (('Nazlı Hala', 'Aunt Nazli'), ('Nazlı’nın Adası', 'Nazli’s Island'), ('Adasında hamur yoğurur, keçileriyle uğraşır.', 'Kneads dough on her island and tries to keep up with her goats.')),
 (('Rıza Kaptan', 'Captain Riza'), ('Otogar', 'Bus station'), ('Pembe otobüsün şoförü.', 'Drives the pink bus.')),
 (('Müzeyyen', 'Muzeyyen'), ('Otogar', 'Bus station'), ('Yirmi yıldır bilet keser, otobüse hiç binmemiş.', 'Has sold tickets for twenty years and never once taken the bus.')),
 (('Hacer Teyze', 'Aunt Hacer'), ('Otogar', 'Bus station'), ('Torununa üç kavanoz turşu götürüyor.', 'On her way to her grandchild with three jars of pickles.')),
 (('Kerem', 'Kerem'), ('Otogar', 'Bus station'), ('Şehirdeki ablasının yanına gitmek için bekliyor.', 'Waiting for a ride to his sister in the city.')),
 (('Nilüfer', 'Nilufer'), ('Müze', 'Museum'), ('Müzede çalışır, boş rafına yakışacak bir parça arar.', 'Works at the museum and has one shelf left to fill.')),
 (('Tayfun', 'Tayfun'), ('Şehir', 'City'), ('Kargocu. Şehirden aldıklarını çiftliğine getirir.', 'The courier who brings your city shopping to the farm.')),
 (('Suzan', 'Suzan'), ('Şehir', 'City'), ('Şehrin çaycısı.', 'Serves tea in the city.')),
 (('Ece', 'Ece'), ('Şehir', 'City'), ('Kaldırım çizgilerine basmadan yürüyen çocuk.', 'A child who walks without stepping on the lines.')),
 (('Muhtar Şevket', 'Headman Sevket'), ('Martı Köyü', 'Gull Village'), ('Köyün muhtarı. Kapısı da çayı da herkese açık.', 'Runs the village. His door is always open and the tea is always on.')),
 (('Kahveci Hayri', 'Hayri the Teaman'), ('Martı Köyü', 'Gull Village'), ('Kahvehaneyi işletir, tavlada hiç yenilmediğini söyler.', 'Runs the teahouse and claims he has never lost at backgammon.')),
 (('Balıkçı Deniz', 'Deniz the Fisher'), ('Martı Köyü', 'Gull Village'), ('Sabah denizde, öğlen balık pazarında. Mine’nin babası.', 'At sea in the morning, at the fish market by noon. Mine’s father.')),
 (('Mine', 'Mine'), ('Martı Köyü', 'Gull Village'), ('Deniz’in kızı. Bütün martılara aynı adı vermiş: Şeref.', 'Deniz’s daughter. She gave every seagull the same name: Seref.')),
 (('Öğretmen Leyla', 'Teacher Leyla'), ('Martı Köyü', 'Gull Village'), ('Köy okulunun öğretmeni. Çocuklarla martı sayar.', 'Teaches at the village school and counts seagulls with her class.')),
 (('Hatice Nine', 'Granny Hatice'), ('Martı Köyü', 'Gull Village'), ('Kapısının önünde balık ağı örer.', 'Knits fishing nets by her front door.')),
 (('Arda', 'Arda'), ('Martı Köyü', 'Gull Village'), ('Kocaayak’ı gördüğünü söyleyen çocuk. Kimse ona inanmıyor.', 'The boy who says he saw Bigfoot. Nobody believes him.')),
 (('Oduncu Halit', 'Halit the Woodcutter'), ('Çam Korusu', 'Pine Grove'), ('Beli tutulan yaşlı oduncu.', 'An old woodcutter with a bad back.')),
 (('İhsan Dede', 'Grandpa Ihsan'), ('Fener Burnu', 'Lighthouse Cape'), ('Feneri hiç söndürmeyen bekçi.', 'The keeper who has never let the lighthouse go dark.')),
 (('İpek', 'Ipek'), ('Köy Parkı', 'Village Park'), ('Kumdan kale yapar, salıncakta sıra sayar.', 'Builds sandcastles and keeps count at the swings.')),
 (('Poyraz', 'Poyraz'), ('Köy Parkı', 'Village Park'), ('Hep koşan, top peşindeki çocuk.', 'Always running, usually after a ball.')),
 (('Asya', 'Asya'), ('Köy Parkı', 'Village Park'), ('Az konuşur, kuşların resmini çizer.', 'Says little and draws the birds.')),
 (('Tuna', 'Tunar'), ('Köy Parkı', 'Village Park'), ('Basket potasından ayrılmaz.', 'Never leaves the basketball hoop.')),
 (('Doruk', 'Doruk'), ('Köy Parkı', 'Village Park'), ('Kum havuzunun ustası. Cepleri hep kum dolu.', 'King of the sandpit, with pockets full of sand.')),
 (('Çardakçı Sevim', 'Sevim the Host'), ('Gelgit Kıyısı', 'Tide Shore'), ('Şehirden dönüp Ay Çardağı’nı açmış.', 'Came back from the city to open the Moon Pavilion.')),
 (('Balıkçı Yakup', 'Yakup the Angler'), ('Gelgit Kıyısı', 'Tide Shore'), ('Kırk yıldır olta atar, pek balık tutamaz.', 'Forty years of fishing and very few fish.')),
 (('Nehir', 'Nehir'), ('Gelgit Kıyısı', 'Tide Shore'), ('Yakup’un torunu. Kedisi Midye’yle gizli bir dilleri var.', 'Yakup’s granddaughter. She shares a secret language with her cat.')),
 (('Mızıkçı Cemil', 'Cemil the Harmonica Man'), ('Gelgit Kıyısı', 'Tide Shore'), ('Adaya bir haftalığına gelmiş, beş yıldır gitmemiş.', 'Came to the island for a week and stayed five years.'))]
YEMEK = [('corba',[('havuc',3),('sut',1)],80,('Baştan açık','Open from the start')),('recel',[('cilek',2)],280,('Gül Nine ile 1 kalp','1 heart with Granny Rose')),('mekmek',[('misir',2),('yumurta',1)],210,('Gül Nine ile 2 kalp','2 hearts with Granny Rose')),('bugulama',[('balik',2),('domates',1)],65,('Gül Nine ile 3 kalp','3 hearts with Granny Rose')),('borek',[('yumurta',2),('sut',1),('patates',2)],230,('Tarif yan görevi','The recipe side quest')),('kurabiye',[('un',1),('yumurta',1)],500,('Değirmenden ilk un','First flour from the mill')),('kuymak',[('un',1),('sut',2)],560,('Değirmenden ilk un','First flour from the mill'))]
MADEN = [('komur',8,3,('Tahta kazma','Wooden pickaxe')),('demir',14,5,('Tahta kazma','Wooden pickaxe')),('altintas',30,8,('Demir kazma','Iron pickaxe')),('elmas',90,15,('Altın kazma','Gold pickaxe'))]
ALET = [(('Demir','Iron'),150,[('komur',6),('demir',6)],4),(('Altın','Gold'),400,[('komur',10),('altintas',8)],3),(('Elmas','Diamond'),900,[('komur',14),('elmas',4)],2)]
YER = [(('Çiftlik ve ev','Farm and home'),('Tarlan, evin ve küçük bir gölet. Sağ alttaki SÜSLE düğmesiyle döşersin.','Your field, your house and a small pond. Use Decorate to furnish them.')),
 (('Köy meydanı','Village square'),('Pembe çınar, pazar tezgâhları ve köylülerin çoğu burada.','Home of the pink plane tree, the market stalls and most villagers.')),
 (('Hayvan çiftliği','Animal farm'),('Kümes, ağıl ve ördek göleti. Zeynep ile Elif burada çalışır.','Coop, pens and a duck pond, looked after by Zeynep and Elif.')),
 (('Eski Tarlalar','Old Fields'),('İkinci tarla, mısır unu öğüten değirmen ve 17. bölümde onardığın eski depo. Kooperatif de burada.','A second field, the mill that grinds cornmeal, and the old barn you repair in chapter 17. The co-op is here too.')),
 (('Orman ve Kayalık Orman','Forest and Rocky Woods'),('Odun kesilir, gölette balık tutulur. Mağara yolun sonundadır.','Chop wood and fish in the pond. The cave is at the end of the path.')),
 (('Mağara ve Alt Maden','Cave and Deep Mine'),('Taş, kristal, kömür, demir, altın ve elmas. Huysuz jölelere dikkat.','Stone, crystal, coal, iron, gold and diamonds. Mind the grumpy slimes.')),
 (('Demirci Yolu','Blacksmith Road'),('Rüstem Usta’nın atölyesi ve Oyun Evi.','Master Rustem’s workshop and the Game House.')),
 (('Sera ve Yusuf’un bahçesi','Greenhouse and Yusuf’s garden'),('Serada her mevsimin ekini yetişir. Nadir tohumlar bahçede saklı.','Everything grows in the greenhouse all year. Rare seeds are hidden in the garden.')),
 (('Sahil ve Nazlı’nın Adası','Beach and Nazli’s Island'),('Balık, deniz kabuğu ve sandalla gidilen bir ada.','Fish, seashells and an island you reach by rowboat.')),
 (('Köy Parkı','Village Park'),('Banklar, oyun alanı, basket ve penaltı.','Benches, a playground, basketball and penalty kicks.')),
 (('Otogar, şehir ve müze','Bus station, city and museum'),('Pembe otobüsle gidilir. Dükkânlardan aldıkların koliyle çiftliğe gelir.','Take the pink bus. What you buy in the shops is delivered to your farm.')),
 (('Martı Köyü ve Fener Burnu','Gull Village and Lighthouse Cape'),('Fener Adası’nın köyü, korusu, gelgit kıyısı ve gizli geçitleri.','The lighthouse island, with its village, grove, tidal shore and hidden passages.'))]
BOLUM = [('Solan Çınar', 'The Fading Sycamore'), ('Fenerin Işığı', 'Lantern Light'), ('Dedenin Defteri', 'Grandpa’s Notebook'), ('Unutulan Söz', 'The Forgotten Promise'), ('Hep Birlikte', 'All Together'), ('Tuzlu Mektup', 'The Salty Letter'), ('Mavi Işık', 'Blue Light'), ('Geç Kalan Söz', 'A Late Promise'), ('Karşı Kıyının Işığı', 'Light Across the Water'), ('Adanın Sakinleri', 'Island Folk'), ('Yavaş Yolcu', 'The Slow Traveler'), ('Uzaktaki Işık', 'The Distant Light'), ('Hiç Sönmeyen Fener', 'The Light That Never Went Out'), ('Kayıp Sayfalar', 'The Lost Pages'), ('İki Fener Konuşur', 'Two Lighthouses Talk'), ('Martı’nın Sandığı', 'The Gull’s Chest'), ('Deponun Duvarı', 'The Barn Wall'), ('Eksik Çuval', 'The Missing Sack'), ('Yol Açık', 'Open Road'), ('Şevket’in Sayısı', 'Şevket’s Count'), ('Hasat Panayırı', 'Harvest Fair')]
# senlik: mevsim, hangi yil (1, 2; 0 her yil), ad, ev sahibi, hatira
SENLIK = [(0,1,('Uçurtma Şenliği','Kite Festival'),('Can','Jan'),('Duvar uçurtması','A wall kite')),(0,2,('Gül Günü','Rose Day'),('Gül Nine','Granny Rose'),('Cam fanusta solmayan gül','A rose under glass that never fades')),
 (1,1,('Deniz Şenliği','Sea Festival'),('Kemal','Kemal'),('Yarış flamalı boyalı kürek','A painted oar with a race pennant')),(1,2,('Ateş Böceği Gecesi','Firefly Night'),('İdris','Idris'),('Işık kavanozu','A jar of light')),
 (2,1,('Hasat Panayırı','Harvest Fair'),('Zeynep','Zeynep'),('Balkabağı feneri','A smiling pumpkin lantern')),(2,2,('Yaprak Masalları','Leaf Tales'),('Gül Nine','Granny Rose'),('Masal kitabı','A storybook')),
 (3,1,('İlk Kar','First Snow'),('Can','Jan'),('Kar küresi','A snow globe')),(3,2,('Buz Fenerleri','Ice Lanterns'),('Defne','Defne'),('Buz feneri','A little ice lantern that never melts')),(3,0,('Yılın Son Gecesi','Last Night of the Year'),('Gül Nine','Granny Rose'),('Köyün albümü','The town album'))]
# kooperatif (js/koop.js): alici, acildigi seviye, bes siparis. Odul: satis toplami x 1,35; besinci siparis x 1,7; 10'a yuvarlanir
SATIS = {k: v for k, _, _, v, _, _ in EKIN} | {k: v for k, _, v, _ in YEMEK} | dict(yumurta=10, sut=20, odun=5, kristal=30, oyumurta=14, un=400, tursu=144, peynir=96)
KOOP = [(('Nazlı Hala','Aunt Nazli'),1,['un3 yumurta16','bugday36 odun30','sut18 yumurta24 domates20','misir30 un4 yumurta20','un6 recel6 cilek24']),
 (('Kahveci Hayri','Hayri the Teaman'),1,['sut20 odun20','kahve10 sut12','yumurta28 sut16 patates20','kahve12 cilek24 sut14','kahve14 kurabiye5 recel4']),
 (('Suzan','Suzan'),1,['salatalik32 domates16','yumurta28 havuc40','domates44 salatalik20','salatalik36 patates30 domates24','cilek36 recel6 gul16']),
 (('Çardakçı Sevim','Sevim the Host'),2,['gul20 cilek10','cilek24 sut22','ananas6 gul14','salatalik36 gul20 cilek20','ananas8 cilek30 sut16']),
 (('Öğretmen Leyla','Teacher Leyla'),3,['domates30 salatalik30 havuc30','patates36 salgam24','misir36 salgam30','aycicegi12 odun40','corba8 borek5 mekmek5']),
 (('Nilüfer','Nilufer'),4,['peynir10 bugday20','tursu14 gul16','oyumurta20 patlican16 peynir8','peynir14 kristal10','pirinc30 tursu12 kuymak4'])]
SEVIYE = [(0,('İki alıcı, günde bir sefer','Two buyers, one trip a day')),(6,('Günde iki sefer, iki yeni alıcı','Two trips a day and two more buyers')),(14,('Kendi sandık etiketin ve Öğretmen Leyla','Your own crate label, and Teacher Leyla')),(22,('Kiler köşesi (turşu ve peynir) ve Nilüfer','The pantry corner (pickles and cheese), and Nilufer')),(30,('Köy projeleri','Village projects'))]
PROJE = [(('Okul bahçesi','School garden'),('Martı Köyü','Gull Village'),12000,[('odun',150),('yun',30),('domates',40)]),(('Liman çatısı','Harbor shelter'),('Martı Köyü','Gull Village'),20000,[('odun',250),('demir',40),('yun',40)]),(('Saat kulesi','Clock tower'),('Köy meydanı','Village square'),35000,[('tas',250),('demir',60),('altintas',20)])]

SIRA = list(O)
Y = {
'tr': dict(oyunlar='Oyunlar', iletisim='İletişim', dil='English', incele='Oyunu incele', fragman='Fragmanı izle', oynanis='Oynanışı izle', haber='Çıkınca haber al', yakin="Android testine katıl", studyo='Viscora Games, tek kişilik bağımsız bir oyun stüdyosu. Oyunları Hamza Eren Karkın tasarlıyor ve çoğunlukla hazır motor kullanmadan, sıfırdan kodluyor.', ben='Geliştiriciyi tanı', basin='Basın kiti', oldrose='Oldrose Town’dan görüntüler', pdf='CV’yi indir (PDF)', play="Google Play'den indir", ios="App Store'dan indir",
  baslik='Viscora Games | Oldrose Town ve bağımsız mobil oyunlar', acik='Hamza Eren Karkın’ın tek kişilik oyun stüdyosu Viscora Games. Oldrose Town, Maze of Fear 3D, Hata 404 ve Crown of Ash burada.', h1='Solan pembe çınarın sırrını çöz, çiftliğini kur.', diger='Diğer oyunlar', sonp='Bir hata bulduysan ya da aklında bir fikir varsa yaz.',
  neler='Oyunda neler var', kareler='Ekran görüntüleri', teknik='Nasıl yapıldı', emek='Emeği geçenler', gizlilik='Gizlilik politikası', kapat='Kapat', once='Önceki', sonra='Sonraki', buyut='Büyüt', deneyim='Deneyim', egitim='Eğitim', beceri='Beceriler', dilr='Yabancı dil', yok='Bu sayfa labirentte kaybolmuş', yokp='Aradığın adres yok ya da taşındı.', yokb='Ana sayfaya dön'),
'en': dict(oyunlar='Games', iletisim='Contact', dil='Türkçe', incele='See the game', fragman='Watch the trailer', oynanis='Watch gameplay', haber='Tell me when it’s out', yakin='Join the Android test', studyo='Viscora Games is a one-person independent studio. Hamza Eren Karkın designs the games and codes them from scratch, mostly without an off-the-shelf engine.', ben='Meet the developer', basin='Press kit', oldrose='A look at Oldrose Town', pdf='Download CV (PDF)', play='Get it on Google Play', ios='Download on the App Store',
  baslik='Viscora Games | Oldrose Town and other indie mobile games', acik='Viscora Games is the one-person studio of Hamza Eren Karkın, maker of Oldrose Town, Maze of Fear 3D, Hata 404 and Crown of Ash.', h1='Find out why the pink sycamore is fading, and build your farm.', diger='Other games', sonp='Found a bug or have an idea? Write to us.',
  neler='What’s in the game', kareler='Screenshots', teknik='How it’s made', emek='Credits', gizlilik='Privacy policy', kapat='Close', once='Previous', sonra='Next', buyut='Enlarge', deneyim='Experience', egitim='Education', beceri='Skills', dilr='Languages')}
e = html.escape
CSS = re.sub(r'\n\s*', '', open(K + '/stil.css', encoding='utf-8').read()); JS = open(K + '/betik.js', encoding='utf-8').read()

def boyut(yol):  # webp/png olculeri: sayfa yuklenirken kaymasin
    b = open(f'{S}/assets/img/{yol}', 'rb').read(40)
    if b[:4] == b'\x89PNG': return int.from_bytes(b[16:20], 'big'), int.from_bytes(b[20:24], 'big')
    if b[12:16] == b'VP8 ': return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    if b[12:16] == b'VP8X': return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
    n = int.from_bytes(b[21:25], 'little'); return (n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1
def img(kok, yol, alt='', ek='', olcu='(max-width:860px) 240px, 550px'):  # telefonda 240px: 3x ekranda 720'lik kopya yeter
    w, h = boyut(yol); k = yol[:-5] + '-k.webp'; s = ''
    if yol.endswith('.webp') and os.path.exists(f'{S}/assets/img/{k}'): s = f' srcset="{kok}assets/img/{k} 720w, {kok}assets/img/{yol} {w}w" sizes="{olcu}"'
    return f'<img src="{kok}assets/img/{yol}"{s} width="{w}" height="{h}" alt="{e(alt)}"{ek}>'
ILK, SON = ' fetchpriority="high"', ' decoding="async" fetchpriority="low"'  # hepsi hemen iner, once ustteki
LOGO = ' class="logo"'
def R(ad, l): return (ad if ad.endswith('.webp') else ad + '-{l}.webp').replace('{l}', l)

def sayfa(l, yol, baslik, acik, resim, govde, js=False, gizlilik='', tema='', ust='', sahne='deniz', ld=None):
    t = Y[l]; kok = '../' if l == 'en' else ''; ana = kok + ('en/' if l == 'en' else ''); url = lambda x: f'{SITE}/{"en/" if x == "en" else ""}{yol}'.replace('index.html', '')
    diger = kok + ('en/' if l == 'tr' else '') + yol; dl = 'en' if l == 'tr' else 'tr'
    g = f'<a href="{gizlilik}">{t["gizlilik"]}</a>' if gizlilik else ''
    font = lambda f: f'<link rel="preload" href="{kok}assets/font/{f}" as="font" type="font/woff2" crossorigin>'
    return f'''<!doctype html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(baslik)}</title><meta name="description" content="{e(acik)}">
{font('schibsted-grotesk-latin-wght-normal.woff2')}{font('schibsted-grotesk-latin-ext-wght-normal.woff2')}
<style>{CSS.replace('@K@', kok)}</style>
<link rel="canonical" href="{url(l)}"><link rel="alternate" hreflang="tr" href="{url('tr')}"><link rel="alternate" hreflang="en" href="{url('en')}"><link rel="alternate" hreflang="x-default" href="{url('en')}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Viscora Games"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(acik)}"><meta property="og:image" content="{SITE}/assets/img/{resim}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""}<link rel="icon" href="{kok}assets/img/ikon.png">
<script>if(/Android/i.test(navigator.userAgent))document.documentElement.classList.add("android")</script><script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script></head>
<body{f' class="t-{tema}"' if tema else ''}>{f'<div class="sahne {sahne}">' if ust else ''}<div class="w"><header><a class="ad" href="{ana}index.html"><img src="{kok}assets/img/viscora-simge.png" width="42" height="{round(42*boyut("viscora-simge.png")[1]/boyut("viscora-simge.png")[0])}" alt="">Viscora Games</a><nav><a href="{ana}index.html#oyunlar">{t['oyunlar']}</a><a href="{ana}wiki.html">Wiki</a><a href="{ana}cv.html">CV</a><a href="{diger}" lang="{dl}" hreflang="{dl}">{t['dil']}</a></nav></header>{ust + '</div></div><div class="w">' if ust else ''}
<main>{govde}</main>
<footer id="iletisim">{'' if tema else img(kok, 'kedi.png', '', ' class="kedi"')}<h2>{t['iletisim']}</h2><p class="soft">{t['sonp']} <a href="mailto:{MAIL}">{MAIL}</a></p>
<div class="sira"><a href="{INSTA}">Instagram</a><a href="{TIKTOK}">TikTok</a><a href="{YOUTUBE}">YouTube</a><a href="{GITHUB}">GitHub</a><a href="{APPLE_DEV}">App Store</a><a href="{PLAY_DEV}">Google Play</a>{g}</div></footer></div>
{f'<script>{JS}</script>' if js else ''}</body></html>'''

KISI = {'@type': 'Person', '@id': SITE + '/#hamza', 'name': 'Hamza Eren Karkın', 'url': SITE + '/cv.html', 'image': SITE + '/assets/img/hamza-eren-karkin.webp', 'jobTitle': 'Game developer', 'sameAs': [LINKEDIN, GITHUB]}
STUDYO = {'@type': 'Organization', '@id': SITE + '/#studyo', 'name': 'Viscora Games', 'url': SITE + '/', 'logo': SITE + '/assets/img/viscora-logo-kare.png', 'email': MAIL, 'founder': {'@id': KISI['@id']}, 'sameAs': [INSTA, TIKTOK, YOUTUBE, GITHUB, PLAY_DEV, APPLE_DEV]}
def graf(*x): return {'@context': 'https://schema.org', '@graph': list(x)}
BASLIK = {'oldrose-town': ('çiftlik ve hikâye oyunu', 'cozy farming and story game'), 'maze-of-fear': ('korku ve labirent oyunu', 'first-person horror maze game'), 'hata-404': ('kule savunması oyunu', 'tower defense inside a PC'), 'crown-of-ash': ('piksel idle RPG', 'pixel idle RPG')}
def oyun_ld(k, l):
    d, x, m = O[k], O[k][l], MAGAZA[k]; on = 'en/' if l == 'en' else ''
    v = {'@type': ['VideoGame', 'MobileApplication'], 'name': d['ad'], 'url': f'{SITE}/{on}{k}.html', 'description': x['ozet'], 'inLanguage': l, 'image': f'{SITE}/assets/img/paylas-{k}.jpg', 'genre': x['tek'][0][1].split(', '), 'applicationCategory': 'GameApplication', 'operatingSystem': ('iOS, Android' if m['play'] else 'iOS') if m['ios'] else 'Android', 'gamePlatform': ('iOS, Android' if m['play'] else 'iOS') if m['ios'] else 'Android', 'author': {'@id': KISI['@id']}, 'publisher': {'@id': STUDYO['@id']}}
    if m['ios'] or m['play']: v['installUrl'] = m['ios'] or m['play']; v['offers'] = {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD', 'url': m['ios'] or m['play']}
    return graf(v, STUDYO, KISI)

def dugme(k, l):
    m, t = MAGAZA[k], Y[l]; b = ''
    if m['ios']: b += f'<a class="btn{"" if m["play"] else " ios"}" href="{m["ios"]}">{t["ios"]}</a>'
    if m['play']: b += f'<a class="btn play" href="{m["play"]}">{t["play"]}</a>'
    elif m['ios']: b += f'<a class="btn and" href="oyna.html#android">{t["yakin"]}</a>'  # her cihazda gorunur; test adimlarina gider
    return b or f'<a class="btn" href="{INSTA}">{t["haber"]}</a>'

# Ana sayfa: Oldrose Town agirlikli. SOZ sirasi assets/img/koylu.png ile ayni; sozler wikideki sevilen hediyelere dayanir.
SOZ = [('Aç mısın? Sofra hazır.','Hungry? The table is set.'),('Bana ayçiçeği getirene çiçek tacı var.','Bring me sunflowers and there’s a flower crown in it for you.'),('Altını severim. Balık buğulamaya da hayır demem.','I like gold. I won’t say no to steamed fish either.'),('Bir börekle dost oluruz.','One savory pastry and we’re friends.'),('Kristal mi buldun? Göster, göster!','You found a crystal? Show me, show me!'),('Bir bardak sütle günüm güzelleşir.','A glass of milk makes my whole day.'),('Ormanda çorba daha lezzetli olur.','Soup tastes better in the forest.'),('Mısır varsa ben de varım.','If there’s corn, I’m in.'),('Mısır ekmeğini kim yaptıysa eline sağlık.','Whoever made the cornbread, bless you.'),('Altın taşı getir, kazmanı konuşalım.','Bring me gold ore and we’ll talk about your pickaxe.')]
# dogdugun ay: ay, is, resim (koylu-2.png ise 100+sira)
AYIS = [(('Ocak','January'),('balıkçı','the fisher'),112),(('Şubat','February'),('çiftçi','the farmer'),2),(('Mart','March'),('madenci','the miner'),4),(('Nisan','April'),('aşçı','the cook'),0),(('Mayıs','May'),('arıcı','the beekeeper'),5),(('Haziran','June'),('muhtar','the village head'),110),(('Temmuz','July'),('kahveci','the teahouse keeper'),111),(('Ağustos','August'),('oduncu','the woodcutter'),6),(('Eylül','September'),('demirci','the blacksmith'),9),(('Ekim','October'),('çoban','the shepherd'),8),(('Kasım','November'),('değirmenci','the miller'),7),(('Aralık','December'),('dedikoducu','the town gossip'),101)]
SAHNE = [('oldrose-hasat',('Ek, topla, sat','Plant, harvest, sell'),('Havuçla başla, karpuza kadar git. Ürünler kurumaz, geç kaldın diyen yok.','Start with carrots and work your way up to watermelons. Nothing withers, so you can’t be late.')),
 ('oldrose-arilik.webp',('Arılığa uğra','Visit the bee yard'),('Salih’in kovanlarından bal süz, yan bahçedeki ağaçlardan meyve topla.','Strain honey from Salih’s hives and pick fruit in the orchard next door.')),
 ('oldrose-kis-meydan',('Kar yağınca meydana koş','Snow day in the square'),('Kış gelince köy beyaza bürünür. Kartopunda Gül Nine’yi hafife alma.','Winter turns the village white. Don’t underestimate Granny Rose in a snowball fight.')),
 ('oldrose-ev.webp',('Evini döşe','Make it home'),('Yatağın, soban, koca ayıcığın. Nereye ne koyacağına sen karar ver, kedi beğendiği yerde uyusun.','A bed, a stove, a giant teddy bear. Put things where you like and let the cat sleep where it pleases.')),
 ('oldrose-sahil.webp',('Sahilde akşam et','Stay for the sunset'),('İskeleden olta at, deniz kabuğu topla, martıları dinle.','Cast a line from the pier, collect seashells and listen to the gulls.')),
 ('oldrose-sehir',('Pembe otobüse bin','Catch the pink bus'),('Şehre in, vitrinlere bak, evine yeni eşyayla dön.','Head into the city, browse the shops and come home with something new.'))]
def koylu_stil(n):  # tek kare: 32 piksellik resim, --o kat buyuk
    b, i = ('-2', n - 100) if n >= 100 else ('', n); return b, i
def anasayfa(l):
    t = Y[l]; kok = '../' if l == 'en' else ''; x = O['oldrose-town'][l]; i = int(l == 'en'); T = lambda a, b: (a, b)[i]
    cumle = lambda k: O[k][l]['ozet'].split('. ')[-1 if k == 'maze-of-fear' else 0].rstrip('.') + '.'
    ot = ''.join(f'<a href="{k}.html">{img(kok, O[k].get("kucuk") or R(O[k]["arka"], l), "", SON)}<h3>{O[k]["ad"]}</h3><p class="soft">{cumle(k)}</p><p>{O[k][l]["durum"]}</p></a>' for k in SIRA[1:])
    yaprak = '<div class="yaprak" aria-hidden="true">' + '<i></i>' * 9 + '</div>'
    ust = f"""{yaprak}<div class="giris"><a href="oldrose-town.html">{img(kok, 'oldrose-logo.webp', 'Oldrose Town', LOGO)}</a><h1>{t['h1']}</h1><p>{x['ozet'].split('. ')[-1]} {x['durum']}.</p>
<div class="sira">{dugme('oldrose-town', l)}<a href="oldrose-town.html">{t['incele']}</a></div></div>"""
    kisi = ''.join(f'<button type="button" style="--n:{n}" data-ad="{e(k[0][i])}" data-soz="{e(SOZ[n][i])}" aria-label="{e(k[0][i])}"><b></b></button>' for n, k in enumerate(KOYLU))
    ay = ''.join('<button type="button" data-is="{}" data-r="{}" data-n="{}">{}</button>'.format(e(b[i]), *koylu_stil(r), a[i]) for a, b, r in AYIS)
    satir = ''.join(f'<div class="satir"><div>{img(kok, R(g, l), "", SON)}</div><div><h3>{a[i]}</h3><p>{b[i]}</p></div></div>' for g, a, b in SAHNE)
    return sayfa(l, 'index.html', t['baslik'], t['acik'], 'paylas-viscora.jpg', f"""<section><h2>{T('Kasabalılara dokun, konuşsunlar', 'Tap a villager and say hello')}</h2>
<div class="yol"><div class="yolic"><p class="balon" aria-live="polite"><strong>{e(KOYLU[0][0][i])}</strong><span>{e(SOZ[0][i])}</span></p>{kisi}</div></div></section>
<section><h2>{T('Kasabada seni neler bekliyor', 'What’s waiting in town')}</h2><div class="satirlar">{satir}</div></section>
<section class="ayis"><div><h2>{T('Doğduğun ay, kasabadaki işin', 'Your birth month is your job in town')}</h2><div class="aylar">{ay}</div></div>
<div class="sonuc" aria-live="polite" data-kalip="{T('{ay} doğumluysan kasabada {is} sensin.', 'Born in {ay}? In town, you’re {is}.')}" data-paylas="{T('Ben Oldrose Town’da {is} çıktım. Sen ne çıktın?', 'In Oldrose Town, I’m {is}. What are you?')}"><b></b><p>{T('Ayını seç, işin burada çıksın.', 'Pick your month to see your job.')}</p><button type="button" class="btn" hidden data-tamam="{T('Kopyalandı', 'Copied')}">{T('Arkadaşına sor', 'Ask a friend')}</button></div></section>
<section><h2>{T('Fragman', 'Trailer')}</h2>{video('oldrose-town', l)}</section>
<section class="cagri">{img(kok, 'kedi.png', '', '')}<div><h2>{T('Kedi seni kapıda bekliyor', 'The cat is waiting at the door')}</h2><p class="soft">{T('Oldrose Town ücretsiz. İnternetsiz de oynanır.', 'Oldrose Town is free, and it plays offline.')}</p><div class="sira">{dugme('oldrose-town', l)}<a href="wiki.html">Wiki</a></div></div></section>
<section class="tanit">{img(kok, 'viscora-logo.webp', 'Viscora Games', SON)}<div><p class="studyo">{t['studyo']}</p><div class="sira"><a href="cv.html">{t['ben']}</a><a href="{INSTA}">{T('Yapım günlüğü Instagram’da', 'Follow the making of on Instagram')}</a></div></div></section>
<section id="oyunlar" class="kucuk"><h2>{t['diger']}</h2><div class="oyunlar">{ot}</div></section>""", True, ust=ust, ld=graf({'@type': 'WebSite', 'name': 'Viscora Games', 'alternateName': ['Viscora', 'viscoragame.com'], 'url': SITE + '/', 'inLanguage': ['tr', 'en'], 'publisher': {'@id': STUDYO['@id']}}, STUDYO, KISI))

def video(k, l):
    d, t = O[k], Y[l]; kok = '../' if l == 'en' else ''; yt = d.get('yt', {}).get(l); izle = f'{d["ad"]}: {t["fragman"] if yt else t["oynanis"]}'
    simge = '<span class="cal" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30"><path fill="currentColor" d="M7 4l14 8-14 8z"/></svg></span>'
    bas = f'<a class="oynat" href="https://www.youtube.com/watch?v={yt}" data-yt="{yt}" data-ad="{d["ad"]}" aria-label="{izle}">' if yt else f'<a class="oynat" href="{kok}assets/video/{d["mp4"]}" aria-label="{izle}">'
    return f'{bas}{img(kok, R(d["afis"], l), "", SON, "(max-width:860px) 240px, 1120px")}{simge}</a>'

def oyun(k, l):
    d, x, t = O[k], O[k][l], Y[l]; kok = '../' if l == 'en' else ''
    bas = f'<h1>{img(kok, d["logo"], d["ad"], LOGO)}</h1>' if d.get('logo') else f'<h1>{d["ad"]}</h1>'
    kar = ''.join(f'<button type="button" aria-label="{t["buyut"]}: {e(a)}">{img(kok, R(n, l), a, SON)}</button>' for n, a in zip(d['kareler'], x['alt']))
    ek = f'<a href="wiki.html">Oldrose Town Wiki</a><a href="press.html">{t["basin"]}</a>' if k == 'oldrose-town' else ''
    emek = f'<section class="emek"><h2>{t["emek"]}</h2><p>{d["emek"][l]}</p></section>' if d['emek'] else ''
    tema = {'maze-of-fear': 'maze', 'hata-404': 'hata', 'crown-of-ash': 'crown'}.get(k, '')
    ust = f'''<div class="giris">{bas}<p>{x['ozet']}</p><p class="durum">{x['durum']}</p><div class="sira">{dugme(k, l)}{ek}</div></div>'''
    return sayfa(l, k + '.html', f'{d["ad"]}: {BASLIK[k][l == "en"]} | Viscora Games', x['ozet'], f'paylas-{k}.jpg', f'''<section>{video(k, l)}</section>
<section><h2>{t['kareler']}</h2><div class="kareler">{kar}</div></section>
<section><h2>{t['neler']}</h2><div class="ozet">{''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in x['oz'])}</div></section>
<section><h2>{t['teknik']}</h2><dl>{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in x['tek'])}</dl></section>{emek}
<dialog aria-label="{t['kareler']}"><img alt=""><div><button type="button">{t['once']}</button><button type="button">{t['sonra']}</button><button type="button">{t['kapat']}</button></div></dialog>''', True, d['gizlilik'], tema, ust, 's-' + tema if tema else 'deniz', oyun_ld(k, l))

def oyna(l):  # Instagram biyografisindeki tek baglanti: viscoragame.com/oyna  (MAGAZA'da play dolunca adimlar kalkar, tek dugme olur)
    d, m, t = O['oldrose-town'], MAGAZA['oldrose-town'], Y[l]; kok = '../' if l == 'en' else ''; T = lambda a, b: b if l == 'en' else a
    adim = lambda url, ad, not_: f'<li><div><a class="btn" href="{url}" target="_blank" rel="noopener">{ad}</a><p>{not_}</p></div></li>'
    ios = f'''<section class="pi"><h2>iPhone {T('ve', 'and')} iPad</h2><a class="btn" href="{m['ios']}">{T('App Store’dan indir', 'Download on the App Store')}</a>
<p>{T('Ücretsiz. Avrupa Birliği ülkelerinde henüz yok.', 'Free. Not available in European Union countries yet.')}</p></section>'''
    if m['play']: andr = f'<section class="pa" id="android"><h2>Android</h2><a class="btn" href="{m["play"]}">{T("Google Play’den indir", "Get it on Google Play")}</a><p>{T("Ücretsiz. Avrupa Birliği ülkelerinde henüz yok.", "Free. Not available in European Union countries yet.")}</p></section>'
    else:
        yol = f"viscoragame.com/{'en/' if l == 'en' else ''}oyna"; chrome = f'intent://{yol}#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=https%3A%2F%2F{yol.replace("/", "%2F")}%3Fadim;end'
        hediye = f'''<div class="hediye"><img src="{kok}assets/img/hediye-bisiklet.webp" width="256" height="176" alt=""><p><b>{T('İlk 50 test oyuncusuna bisiklet hediye!', 'A free bike for the first 50 testers!')}</b> {T('Oyunun başındaki kısa rehberi bitirince bisikletin çiftliğinde seni bekliyor olacak.', 'Finish the short guide at the start of the game and your bike will be waiting on your farm.')}</p></div>''' if TEST_HEDIYE else ''
        andr = f'''<section class="pa" id="android"><h2>Android</h2>{hediye}<p>{T('Oyun Android’de test aşamasında. Üç kısa adımda sen de katıl, ücretsiz.', 'The Android version is in testing. Join in three short steps, for free.')}</p>
<div class="chrome"><a class="btn" href="{chrome}">{T('Başla (Chrome’da açılır)', 'Start (opens in Chrome)')}</a><p>{T('Chrome’da Google hesabın büyük ihtimalle zaten açıktır, şifre sormaz.', 'You are most likely already signed in to Google in Chrome, so no password needed.')}</p><p>{T('Açılmazsa Chrome’a şunu yaz:', 'If it does not open, type this in Chrome:')} <b>{yol}</b></p></div>
<ol class="adim">
{adim(TEST_GRUP, T('Test grubuna katıl', 'Join the test group'), T('Yeni sekmede açılır. “Gruba katıl”a bas, sonra telefonun geri tuşuyla buraya dön. E-posta adresini diğer üyeler görmez.', 'Opens in a new tab. Tap “Join group”, then use your phone’s back button to return here. Other members can’t see your email address.'))}
{adim(TEST_KAYIT, T('Test kullanıcısı ol', 'Become a tester'), T('Yeni sekmede açılır. Aynı Google hesabıyla test kullanıcısı olmayı onayla, sonra geri tuşuyla buraya dön.', 'Opens in a new tab. Using the same Google account, confirm that you want to be a tester, then go back to return here.'))}
{adim(TEST_INDIR, T('Oyunu indir', 'Download the game'), T('Google Play oyunu bulamazsa birkaç dakika sonra yeniden dene.', 'If Google Play can’t find the game, try again in a few minutes.'))}
</ol><p class="son" hidden>{T('Tamamdır, iyi oyunlar! Testten çıkma ve arada uğra: oyunun herkese açılmasına yardım ediyorsun.', 'All set, have fun! Please stay in the test and drop by now and then: you are helping the game open to everyone.')}</p></section>
<script>(()=>{{const u=navigator.userAgent,p=document.querySelector(".pa");if(!/Android/i.test(u))return;if(/Instagram|FBAN|FBAV|musical_ly|Bytedance|TikTok|; wv\\)/i.test(u)&&!/[?&]adim/.test(location.search)){{p.classList.add("uyg");return}}const L=[...p.querySelectorAll(".adim li")];let n=0;try{{n=+localStorage.adim||0}}catch{{}}const c=()=>{{p.classList.add("tek");L.forEach((l,i)=>l.className=i<n?"bitti":i===n?"simdi":"sonra");p.querySelector(".son").hidden=n<3}};L.forEach((l,i)=>l.querySelector("a").addEventListener("click",()=>setTimeout(()=>{{n=Math.max(n,i+1);try{{localStorage.adim=n}}catch{{}}c()}},700)));c()}})()</script>'''
    ust = f'''<div class="giris indir">{img(kok, d['logo'], '', LOGO)}<h1>{T('Oldrose Town’u indir', 'Get Oldrose Town')}</h1>{'' if m['play'] else f'<a class="ios asagi" href="#android">{T("Android telefonun mu var? Adımlar burada", "Have an Android phone? See the steps")}</a>'}{ios}{andr}</div>'''
    return sayfa(l, 'oyna.html', T('Oldrose Town’u indir', 'Get Oldrose Town') + ' | Viscora Games', d[l]['ozet'], 'paylas-oldrose-town.jpg', f'''<section><p class="studyo">{d[l]['ozet']}</p></section><section>{video('oldrose-town', l)}<div class="sira"><a href="oldrose-town.html">{t['incele']}</a></div></section>''', True, d['gizlilik'], ust=ust)

def cv(l):
    c, t = CV[l], Y[l]; kok = '../' if l == 'en' else ''
    dl = lambda b, v, ek='': f'<section class="cvs"{ek}><h2>{b}</h2><dl>{"".join(f"<dt>{a}</dt><dd>{x}</dd>" for a, x in v)}</dl></section>'
    n = 1 if l == 'tr' else 2
    isler = [(f'{k}.html', O[k]['ad'], w[n - 1], tek, O[k][l]['durum']) for k, *w, tek in CV['isler']] + [(u, ad, (a, b)[n - 1], tek, (p, q)[n - 1]) for ad, u, a, b, tek, p, q in CV['digeris']]
    oy = ''.join(f'<div class="is"><h3><a href="{u}">{ad}</a></h3><p>{a}</p><p class="tek">{tek}</p><p class="yer">{d}</p></div>' for u, ad, a, tek, d in isler)
    pdf = f'assets/hamza-eren-karkin-cv-{l}.pdf'
    return sayfa(l, 'cv.html', f'{CV["ad"]} | {"Oyun geliştiricisi, CV" if l == "tr" else "Game developer, CV"}', c['ozet'], 'paylas-viscora.jpg', f'''<div class="cv"><div><h1>{CV['ad']}</h1><p>{c['unvan']}</p><p class="soft">{c['ozet']}</p>
<p class="kagit">{MAIL}, viscoragame.com/cv, github.com/Viscora-Game</p>
<div class="sira"><a class="btn" href="{kok}{pdf}" download>{t['pdf']}</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a><a href="mailto:{MAIL}">{MAIL}</a></div></div>{img(kok, 'hamza-eren-karkin.webp', CV['ad'], ILK)}</div>
{dl(t['deneyim'], c['deneyim'], ' style="margin-top:72px"')}<section class="cvs"><h2>{'Projeler' if l == 'tr' else 'Projects'}</h2><div class="isler">{oy}</div></section>{dl(t['beceri'], c['beceri'])}{dl(t['egitim'], c['egitim'])}{dl(t['dilr'], c['dil'])}''', tema='cv', ld=graf({'@type': 'ProfilePage', 'url': f'{SITE}/{"en/" if l == "en" else ""}cv.html', 'inLanguage': l, 'mainEntity': {**KISI, 'worksFor': {'@id': STUDYO['@id']}, 'alumniOf': 'Bandırma Onyedi Eylül Üniversitesi', 'knowsAbout': c['beceri'][0][1].split(', ')}}, STUDYO))

def basin(l):
    t, x = Y[l], O['oldrose-town'][l]; kok = '../' if l == 'en' else ''; T = lambda a, b: a if l == 'tr' else b
    bilgi = [(T('Oyun', 'Game'), 'Oldrose Town'), (T('Geliştirici', 'Developer'), 'Viscora Games (Hamza Eren Karkın), Türkiye')] + x['tek'][:3] + [x['tek'][5], (T('App Store', 'App Store'), f'<a href="{MAGAZA["oldrose-town"]["ios"]}">{kisalt(MAGAZA["oldrose-town"]["ios"])}</a>')] + ([('Google Play', f'<a href="{MAGAZA["oldrose-town"]["play"]}">{kisalt(MAGAZA["oldrose-town"]["play"])}</a>')] if PLAY_ACIK else []) + [(T('Fragman', 'Trailer'), f'<a href="https://www.youtube.com/watch?v=55dumhNYt6M">youtube.com/watch?v=55dumhNYt6M</a>'), (T('İletişim', 'Contact'), f'<a href="mailto:{MAIL}">{MAIL}</a>')]
    zipad = T('oldrose-town-basin-kiti.zip', 'oldrose-town-press-kit.zip')
    kar = ''.join(f'<a href="{kok}assets/img/{R(n, l)}">{img(kok, R(n, l), a, SON)}</a>' for n, a in zip(O['oldrose-town']['kareler'], x['alt']))
    return sayfa(l, 'press.html', T('Oldrose Town basın kiti | Viscora Games', 'Oldrose Town press kit | Viscora Games'), T('Oldrose Town basın kiti: oyun bilgileri, tanıtım metni, logolar ve ekran görüntüleri.', 'Oldrose Town press kit: fact sheet, description, logos and screenshots.'), 'paylas-oldrose-town.jpg', f'''<div class="kapak"><h1>{T('Oldrose Town basın kiti', 'Oldrose Town press kit')}</h1><p class="soft">{T('Oyunu haber yapmak, incelemek ya da videosunu çekmek isteyenler için. Buradaki görselleri oyunla ilgili içeriklerinde kullanabilirsin.', 'For anyone writing about, reviewing or recording the game. You are welcome to use these images in your coverage.')}</p>
<div class="sira"><a class="btn" href="{kok}assets/basin/{zipad}" download>{T('Hepsini indir (ZIP, 2,5 MB)', 'Download everything (ZIP, 2.5 MB)')}</a><a href="oldrose-town.html">{t['incele']}</a></div></div>
<section><h2>{T('Kısaca', 'Fact sheet')}</h2><dl>{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in bilgi)}</dl></section>
<section class="metin"><h2>{T('Tanıtım metni', 'Description')}</h2><p>{x['ozet']}</p><p>{' '.join(b for _, b in x['oz'][:4])}</p><p>{x['oz'][5][1]}</p></section>
<section><h2>{t['kareler']}</h2><div class="kareler">{kar}</div></section>
<section><h2>{T('Logolar', 'Logos')}</h2><div class="logolar">{img(kok, 'oldrose-logo.webp', 'Oldrose Town', SON)}{img(kok, 'viscora-logo.webp', 'Viscora Games', SON)}</div></section>''', gizlilik=O['oldrose-town']['gizlilik'])
def kisalt(u): return u.split('//')[1].removeprefix('www.').rstrip('/')

def wiki(l):
    i = 0 if l == 'tr' else 1; T = lambda tr, en: (tr, en)[i]; sayi = lambda v: f'{v:g}'.replace('.', ',') if i == 0 else f'{v:g}'
    kucuk = lambda s: s.replace('İ', 'i').replace('I', 'ı').lower() if i == 0 else s.lower()
    ik = lambda k: f'<span class="i" style="background-position:-{ESYA.index(k) * 24}px 0"></span>'
    es = lambda k: ik(k) + AD[k][i]; liste = lambda L: ', '.join(AD[k][i] if n == 0 else kucuk(AD[k][i]) for n, k in enumerate(L)); mal = lambda L: ', '.join(f'{n} {kucuk(AD[k][i])}' for k, n in L)
    altin = lambda v: T(f'{v} altın', f'{v} coins'); gun = lambda sn: f'{sayi(sn / 600)} {T("gün", "day" if sn == 600 else "days")}'
    tablo = lambda b, s: f'<p class="ipucu" hidden>{T("Tablonun devamı için yana kaydır.", "Swipe sideways to see the rest of the table.")}</p><div class="tablo"><table><thead><tr>{"".join(f"<th>{x}</th>" for x in b)}</tr></thead><tbody>{"".join(s)}</tbody></table></div>'
    tr = lambda h, ek='': f'<tr{ek}>{"".join(f"<td>{x}</td>" for x in h)}</tr>'
    ekin = [tr([es(k), altin(a) if a else T('Bedava', 'Free'), altin(s), gun(g), ', '.join(MEVSIM[m][i] for m in mv) or T('Yalnız sera', 'Greenhouse only'), T('Yusuf’un bahçesi', 'Yusuf’s Garden') if u < 0 else altin(u) if u else T('Baştan açık', 'From the start')], f' data-m="{"".join(map(str, mv))}"') for k, mv, a, s, g, u in EKIN]
    hay = [tr([ad[i], es(u), altin(f), T(f'{round(sn / 60)} dakikada bir', f'every {round(sn / 60)} minutes'), n]) for ad, u, f, sn, n in HAYVAN]
    koy = [tr([f'<span class="k" style="background-position:-{n * 48}px 0"></span>{a[i]}', y[i], liste(s), liste(b), f'{MEVSIM[d[0]][i]} {d[1]}', h[i]]) for n, (a, y, s, b, d, h) in enumerate(KOYLU)]
    kom = [tr([f'<span class="k k2" style="background-position:-{n * 48}px 0"></span>', f'<b>{a[i]}</b>, {y[i]}<br>{t[i]}']) for n, (a, y, t) in enumerate(KOMSU)]
    yem = [tr([es(k), mal(m), altin(s), n[i]]) for k, m, s, n in YEMEK]; mad = [tr([es(k), altin(s), n[i], T(f'{dk} dakika', f'{dk} minutes')]) for k, s, dk, n in MADEN]; alet = [tr([a[i], altin(f), mal(m), v]) for a, f, m, v in ALET]
    def sip(m): return [(x.rstrip('0123456789'), int(x[len(x.rstrip('0123456789')):])) for x in m.split()]
    odul = lambda L, n: int(sum(SATIS[k] * v for k, v in L) * (1.7 if n == 4 else 1.35) / 10 + .5) * 10
    sen = [tr([a[i], MEVSIM[m][i], T('10. gün, 17.00’den sonra', 'Day 10, after 5 pm') if not y else T(f'8-9. gün, {y}. yıl', f'Days 8-9, year {y}'), k[i], h[i]]) for m, y, a, k, h in SENLIK]
    koo = [tr([a[i], n + 1, ', '.join(f'{v} {kucuk(AD[k][i])}' for k, v in sip(o)), altin(odul(sip(o), n))]) for a, _, L in KOOP for n, o in enumerate(L)]
    sev = [tr([n + 1, a, b[i]]) for n, (a, b) in enumerate(SEVIYE)]; pro = [tr([a[i], y[i], altin(f), mal(m)]) for a, y, f, m in PROJE]
    B = [
     ('baslangic', T('Başlangıç', 'Getting started'), T(
      '''<ul><li>Toprağa dokun ve ek. Bir daha dokun, sula. Ekin büyüyünce dokunup topla. Parmağını kaydırırsan hepsini birden yaparsın.</li><li>Ekinler kurumaz, geç kalmak diye bir şey yok.</li><li>Bir oyun günü 10 dakika sürer. Her mevsim 10 gündür.</li><li>6 tarla karesiyle başlarsın, ana tarla 20 kareye kadar büyür. Yeni karenin fiyatı 25 altından başlayıp 950 altına çıkar.</li><li>Görevin sol üstte yazar. Üstüne dokunursan seni oraya götürür.</li><li>Oyun kendi kendine kaydeder.</li></ul>''',
      '''<ul><li>Tap the soil to plant, tap again to water, and tap once more to harvest. Swipe to do several at once.</li><li>Crops never wither, so there is no such thing as being late.</li><li>One in-game day lasts 10 minutes. Each season is 10 days long.</li><li>You start with 6 field tiles and the main field grows to 20. A new tile costs 25 coins at first and 950 at the end.</li><li>Your current quest is at the top left. Tap it and it takes you there.</li><li>The game saves on its own.</li></ul>''')),
     ('ekinler', T('Ekinler', 'Crops'), T('<p>Bir ekini yalnız kendi mevsiminde ekebilirsin. Yusuf’un serasında her mevsim her şey yetişir. Fazla ürünü kompost varilinde gübreye çevirirsen sonraki ekinler daha çabuk büyür.</p>', '<p>Outdoors, you can only plant a crop in its own season. In Yusuf’s Greenhouse everything grows all year. Turn spare produce into fertilizer in the compost barrel and the next crops grow faster.</p>')
      + f'<div class="sec"><button type="button" data-m="" aria-pressed="true">{T("Hepsi", "All")}</button>' + ''.join(f'<button type="button" data-m="{n}" aria-pressed="false">{m[i]}</button>' for n, m in enumerate(MEVSIM)) + '</div>' + tablo(T(['Ekin', 'Tohum', 'Satış', 'Büyüme', 'Mevsim', 'Tohumu açma'], ['Crop', 'Seed', 'Sells for', 'Growth', 'Season', 'Unlock']), ekin)),
     ('satis', T('Satış', 'Selling'), T('<p>Pazarda aynı üründen çok satarsan o gün fiyatı önce %60’a, sonra %30’a düşer. Ertesi sabah düzelir. Her şeyi bir günde satmak yerine ürünleri çeşitlendir.</p><p>Fiyatı 15 altının altındaki ürünlerden 20, 50 altının altındakilerden 12, daha pahalılardan 8 tane tam fiyata gider. Köylülerin siparişleri bu düşüşten etkilenmez.</p><p>Her mevsimin 3. günü pazar günüdür: takvimde yazan ürün o gün bir buçuk kat fiyata satılır.</p>', '<p>Sell too much of one item and its price drops to 60%, then 30%, for the rest of that day. It recovers the next morning, so mix what you sell.</p><p>The first 20 of anything under 15 coins sell at full price, 12 of anything under 50, and 8 of anything above that. Villager orders are not affected.</p><p>Day 3 of every season is Market Day. The crop shown on the calendar sells for one and a half times its price.</p>')),
     ('hayvanlar', T('Hayvanlar', 'Animals'), T('<p>Sevilen tavuk erken yumurtlar, o yüzden hayvanlarını okşamayı unutma. Zeynep’i 800 altına işe alırsan ürünleri senin yerine toplar, 1100 altına Elif de katılır.</p>', '<p>A chicken that gets petted lays sooner, so don’t skip the cuddles. Hire Zeynep for 800 coins to collect for you, and Elif for another 1100.</p>') + tablo(T(['Hayvan', 'Ürün', 'İlk fiyat', 'Ne sıklıkta', 'Bir ağılda en çok'], ['Animal', 'Gives', 'First price', 'How often', 'Per pen']), hay)),
     ('koyluler', T('Köylüler', 'Villagers'), T('<p>Her köylüye günde bir hediye verebilirsin. En sevdiği şey 14, beğendiği 8, başka bir hediye 3 puan kazandırır. Doğum gününde puan ikiye katlanır. 20 puan bir kalp eder. Beş kalpte köylü sana bir hediye verir.</p>', '<p>You can give each villager one gift a day. A loved gift is worth 14 points, a liked one 8, anything else 3, and birthdays double it. Every 20 points is one heart. At five hearts, they give you something back.</p>') + tablo(T(['Köylü', 'Nerede', 'En sevdiği', 'Beğendiği', 'Doğum günü', 'Beş kalpte'], ['Villager', 'Where', 'Loves', 'Likes', 'Birthday', 'At five hearts']), koy) + f'<style>.k2{{background-image:url({"" if i == 0 else "../"}assets/img/koylu-2.png);background-size:{len(KOMSU) * 48}px 48px;margin:0}}#koyluler h3{{margin:40px 0 6px}}#koyluler .kom{{min-width:0;width:100%;margin-top:14px}}#koyluler .kom td{{white-space:normal;line-height:1.45}}#koyluler .kom td:first-child{{width:66px;padding-right:12px}}.kom b{{color:var(--ink)}}</style>' + T('<h3>Adada, şehirde ve parkta</h3><p>Hikâyede ve görevlerde tanışacağın diğer köylüler. Bazılarının yerleri hikâye ilerledikçe açılır. Onlara hediye verilmez, kalpleri de yoktur.</p>', '<h3>On the islands, in the city and at the park</h3><p>The other people you meet through the story and side quests. Some of their places open later on. They don’t take gifts and have no hearts.</p>') + f'<table class="kom"><tbody>{"".join(kom)}</tbody></table>'),
     ('yemekler', T('Yemekler', 'Cooking'), T('<p>Yemekler Gül Nine’nin ocağında pişer. Pişirdiğini satabilir ya da hediye edebilirsin. Bütün köylüler ev yemeğini beğenir.</p>', '<p>Food is cooked on Granny Rose’s stove. Sell it or give it away: every villager likes a home-cooked meal.</p>') + tablo(T(['Yemek', 'Malzeme', 'Satış', 'Nasıl açılır'], ['Dish', 'Ingredients', 'Sells for', 'Unlock']), yem)),
     ('takvim', T('Takvim ve şenlikler', 'Calendar and festivals'), T('<p>Takvime meydandaki panodan ya da sağ üstteki saatten bakabilirsin. Bir mevsim 10 gün: 3. gün pazar günü, 5-7. günler maç günü, 8 ve 9. günler şenlik.</p><p>Şenlikler 5. bölüm bitince başlar, meydanda 09.00 ile 21.30 arasında sürer. Her mevsimin iki şenliği var, yıldan yıla sırayla gelir. Sahil daha açılmadıysa yazın Deniz Şenliği yerine Ateş Böceği Gecesi olur. Kaçırdığın şenlik yeniden gelir. Her birinden evine bir hatıra kalır.</p>', '<p>Open the calendar from the board in the square or the clock at the top right. A season has 10 days: Market Day on day 3, match days on days 5 to 7, and a festival on days 8 and 9.</p><p>Festivals start after chapter 5 and run in the square from 9 am to 9:30 pm. Each season has two, and they take turns from year to year. If the beach is not open yet, summer brings Firefly Night instead of the Sea Festival. A festival you miss will come around again, and each one leaves you a keepsake for your home.</p>') + tablo(T(['Şenlik', 'Mevsim', 'Ne zaman', 'Kim düzenler', 'Hatıra'], ['Festival', 'Season', 'When', 'Host', 'Keepsake']), sen)),
     ('kooperatif', T('Kooperatif', 'Co-op'), T('<p>Kooperatif 21. bölüm bitince Eski Tarlalar’daki depoda açılır. Duvardaki tahtadan bir sipariş seç, istenenleri topla, Papatya arabayla götürsün. Süre sınırı yok. Siparişler ürünün normal fiyatından üçte bir kadar fazla, her alıcının beşinci siparişi daha da fazla kazandırır.</p>', '<p>The co-op opens in the barn at the Old Fields once you finish chapter 21. Pick an order from the board, gather what it asks for, and Daisy pulls the cart. There is no time limit. Orders pay about a third more than the usual price, and each buyer’s fifth order pays even more.</p>') + tablo(T(['Seviye', 'Gereken sipariş', 'Ne açılır'], ['Level', 'Orders needed', 'What opens']), sev)
      + '<p style="margin-top:34px">' + T('4. seviyede açılan kilerde 3 salatalıktan bir turşu, 3 sütten bir peynir çıkar. Her biri 5 dakika sürer. Turşu 144, peynir 96 altına satılır.', 'The pantry opens at level 4. Three cucumbers make one jar of pickles and three milk make one cheese, 5 minutes each. Pickles sell for 144 coins and cheese for 96.') + '</p>' + tablo(T(['Alıcı', 'Sipariş', 'İstenen', 'Ödül'], ['Buyer', 'Order', 'Wants', 'Pays']), koo)
      + '<p style="margin-top:34px">' + T('5. seviyede köy projeleri açılır. Üçü sırayla yapılır ve köyde kalıcı olarak durur.', 'Village projects open at level 5. You build the three in order and they stay in the village for good.') + '</p>' + tablo(T(['Proje', 'Nerede', 'Fiyat', 'Malzeme'], ['Project', 'Where', 'Price', 'Materials']), pro)),
     ('maden', T('Maden ve aletler', 'Mining and tools'), T('<p>Mağaradaki gizli kayayı kırınca Alt Maden’e inen merdiven çıkar. Kırılan maden bir süre sonra yeniden çıkar. Jölelere çarparsan bir kalbin gider, beklersen dolar. Kalplerin biterse İdris seni dışarı taşır, bir şey kaybetmezsin.</p>', '<p>Break the hidden rock in the Cave to find the ladder down to the Deep Mine. Ore grows back after a while. Bumping into a slime costs a heart, and hearts refill over time. If you run out, Idris carries you outside and you lose nothing.</p>') + tablo(T(['Maden', 'Satış', 'Gereken kazma', 'Yeniden çıkma'], ['Ore', 'Sells for', 'Pickaxe needed', 'Grows back in']), mad)
      + '<p style="margin-top:34px">' + T('Rüstem Usta kazmanı ve baltanı ayrı ayrı güçlendirir. Fiyatlar tek alet içindir. Tahta aletle iş 6 vuruş sürer.', 'Master Rustem upgrades your pickaxe and axe separately, and prices are per tool. With a wooden tool, a job takes 6 hits.') + '</p>' + tablo(T(['Alet', 'Fiyat', 'Malzeme', 'Kaç vuruş'], ['Tool', 'Price', 'Materials', 'Hits']), alet)),
     ('yerler', T('Yerler', 'Places'), '<dl>' + ''.join(f'<dt>{a[i]}</dt><dd>{b[i]}</dd>' for a, b in YER) + '</dl>'),
     ('hikaye', T('Hikâye', 'Story'), T('<p>Hikâye 21 bölüm. Köy meydanındaki pembe çınar soluyor, nedenini köylülerle birlikte bulacaksın. 17. bölümden sonrası Eski Tarlalar’daki depoda geçer; ürünlerini köyün dışına taşıyacak yolu açarsın.</p>', '<p>The story has 21 chapters. The pink sycamore in the square is fading, and you and the villagers find out why. From chapter 17 on, you fix up the old barn and open a road to sell your harvest beyond the village.</p>') + f'<br><details><summary>{T("Bölüm adlarını göster (ipucu verebilir)", "Show chapter names (may hint at the story)")}</summary><ol>{"".join(f"<li>{b[i]}</li>" for b in BOLUM)}</ol></details>'),
     ('oyun-evi', T('Oyun Evi', 'Game House'), T('<p>Demirci Yolu’ndaki Oyun Evi’nde kart, peluş vinci, dart, jöle atarisi, balık atarisi, langırt ve tavla var. Köy Parkı’nda basket ve penaltı oynanır. Her oyunun günde bir ödülü olur.</p><p>“Parkın Sesi” görevi bitince her mevsimin 5, 6 ve 7. günü maç günüdür. Köylüler parkta toplanır, sen de bir takıma girersin.</p>', '<p>The Game House on Blacksmith Road has cards, a plush claw machine, darts, a slime arcade, a fishing arcade, foosball and backgammon. Basketball and penalty kicks are in the Village Park. Each game gives one prize a day.</p><p>Once you finish the park quest, days 5 to 7 of every season are match days. The villagers meet at the park and you join a team.</p>')),
    ]
    from urllib.parse import quote
    bildir = f"mailto:{MAIL}?subject={quote(T('Oldrose Town Wiki: eksik veya yanlış', 'Oldrose Town Wiki: missing or wrong'))}&amp;body={quote(T('Wikinin hangi bölümü:', 'Wiki section:') + chr(13)+chr(10)*1 + chr(13)+chr(10) + T('Doğrusu veya eksik olan:', 'What is wrong or missing:') + chr(13)+chr(10))}"
    return sayfa(l, 'wiki.html', T('Oldrose Town Wiki: ekinler, hediyeler, yemekler', 'Oldrose Town Wiki: crops, gifts, recipes'), T('Oldrose Town wiki: ekinler, köylülerin sevdiği hediyeler, doğum günleri, yemekler, şenlikler, kooperatif, madenler ve yerler.', 'Oldrose Town wiki: crops, favorite gifts, birthdays, recipes, festivals, co-op orders, ores and places.'), 'paylas-oldrose-town.jpg', f'''<div class="kapak"><h1>Oldrose Town Wiki</h1><p class="soft">{T('Son güncelleme: 26 Aralık 2026. Kooperatif, şenlikler ve 17-21. bölümler iPhone’a 1.3 sürümüyle geliyor. Eski sürümde bazı değerler farklı olabilir.', 'Last updated December 26, 2026. The co-op, the festivals and chapters 17 to 21 come to iPhone with version 1.3. Some values differ in older versions.')}</p>
<div class="sira"><input class="ara" type="search" placeholder="{T('Ara: çilek, Gül Nine, elmas', 'Search: strawberry, Granny Rose')}" aria-label="{T('Wiki’de ara', 'Search the wiki')}"><a href="#bildir">{T('Eksik veya yanlış bildir', 'Report a mistake')}</a></div></div>
<div class="wiki"><aside>{''.join(f'<a href="#{a}">{b}</a>' for a, b, _ in B)}</aside><article>{''.join(f'<section id="{a}"><h2>{b}</h2>{c}</section>' for a, b, c in B)}<p class="yok" hidden>{T('Bununla eşleşen bir şey yok. Daha kısa bir kelime dene.', 'Nothing matches that. Try a shorter word.')}</p><div class="bildir" id="bildir"><h2>{T('Eksik veya yanlış mı var?', 'Something missing or wrong?')}</h2><p>{T('Oyunda gördüğünü bize yaz, kontrol edip wikiye ekleyelim.', 'Tell us what you saw in the game. We will check it and update the wiki.')}</p><div class="sira"><a class="btn" href="{bildir}">{T('Mail ile bildir', 'Report by email')}</a><a href="{INSTA}">{T('Instagram’dan yaz', 'Message us on Instagram')}</a></div><p class="soft">{T('Mail uygulaman açılmazsa adres:', 'If your mail app does not open, write to')} {MAIL}</p></div></article></div>''', True, O['oldrose-town']['gizlilik'])

def yaz(yol, metin):
    p = os.path.join(S, yol); os.makedirs(os.path.dirname(p) or '.', exist_ok=True); open(p, 'w', encoding='utf-8', newline='\n').write(metin)
ADLAR = ['index.html'] + [k + '.html' for k in O] + ['wiki.html', 'cv.html', 'press.html', 'oyna.html']
for l in ('tr', 'en'):
    on = 'en/' if l == 'en' else ''
    for ad, m in zip(ADLAR, [anasayfa(l)] + [oyun(k, l) for k in O] + [wiki(l), cv(l), basin(l), oyna(l)]): yaz(on + ad, m)
t = Y['tr']; h = sayfa('tr', 'index.html', '404 | Viscora Games', t['yokp'], 'paylas-viscora.jpg', f'<div class="kapak"><h1>{t["yok"]}</h1><p class="soft">{t["yokp"]}</p><div class="sira"><a class="btn" href="index.html">{t["yokb"]}</a><a href="en/index.html" lang="en">Home in English</a></div></div>')
yaz('404.html', re.sub(r'<link rel="(canonical|alternate)"[^>]*>', '', h).replace('<title>', '<base href="/"><meta name="robots" content="noindex"><title>'))
def degisim(f):  # sayfanin git'teki son degisiklik tarihi; git yoksa bos
    import subprocess
    try: g = subprocess.run(['git', '-C', S, 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip()
    except OSError: g = ''
    return f'<lastmod>{g}</lastmod>' if g else ''
yaz('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}/{on}{a.replace("index.html", "")}</loc>{degisim(on + a)}</url>' for on in ('', 'en/') for a in ADLAR) + '</urlset>\n')
print('Tamam:', 2 * len(ADLAR), 'sayfa')
