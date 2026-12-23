# 49 TikTok Shop videos: hook + situation are unique; product / info / call-to-action come from pools.
def S(b,g,t,s,v,say): return dict(b=b,g=g,t=t,s=s,v=v,say=say)
def C(i,k): return [
 S('teal','PRODUK','Infinity Probiotics Plus','Suplemen makanan',[f'{k}@280 happy r','bottle@770'],'Ni Infinity Probiotics Plus. Suplemen makanan, dalam bentuk kapsul.'),
 S('kuning','PRODUK','Satu botol','30 kapsul',['bottle@330,1420,1.3','grid'][:1]+['big@780,820:30|kapsul',f'caps@780,1200,1.3'],'Yang ni Infinity Probiotics Plus. Satu botol, tiga puluh kapsul.'),
 S('coral','PRODUK','6 jenis bakteria baik','Dalam setiap kapsul',['bugs@1','bottle@540,1400,.8'],'Dalam Infinity Probiotics Plus, ada enam jenis bakteria baik.'),
 S('biru','PRODUK','Kotak dan botol','Infinity Probiotics Plus',['kotak@300','bottle@760'],'Kenalkan, Infinity Probiotics Plus. Kotak putih, botol kaca macam ni.'),
 S('ungu','PRODUK','Apa ada dalam ni?','Bakteria baik + inulin',['bottle@300,1400,1.3','bug@760,740,1.7','leaf@760,1120,1.5'],'Infinity Probiotics Plus ni, bakteria baik campur dengan inulin, sejenis serat.'),
 S('hijau','PRODUK','Infinity Probiotics Plus','Kecil je botol dia',[f'{k}@790 happy l','bottle@320,1420,1.2'],'Yang aku tunjuk ni, Infinity Probiotics Plus. Botol dia kecil je.'),
][i]
def D(i,k): return [
 S('dapur','CARA MAKAN','Sebiji sehari','Dewasa, lepas makan',[f'{k}@270 happy r','plate@760,900,1.4','caps@760,640,1.2'],'Orang dewasa, sebiji je sehari, lepas makan.'),
 S('kuning','KIRA','Cukup sebulan','30 kapsul = 30 hari',['grid'],'Sehari sebiji. Jadi satu botol, cukup untuk sebulan.'),
 S('hijau','RAMUAN','Inulin 100 mg','Sejenis serat',['leaf@330,760,2','onion@740,760,1.7','big@540,1130:100|mg inulin'],'Setiap kapsul ada seratus miligram inulin. Tu sejenis serat.'),
 S('biru','RAMUAN','Kapsul sayuran','Ada tulis pada label',['label@320,860,1.9','caps@760,760,1.9','leaf@760,1080,1.5'],'Kulit kapsul dia pun jenis sayuran. Ada tulis kat label.'),
 S('kedai','SEMAK','Baca label dulu','Ramuan, dos, tarikh luput',[f'{k}@270 ok r','label@740,860,1.9','mag@800,980,1'],'Sebelum makan, baca label dulu. Ramuan, dos, tarikh luput.'),
 S('coral','PENTING','Ada makan ubat?','Tanya doktor dulu',[f'{k}@280 ok think','steto@760,860,1.7'],'Kalau ada penyakit, atau tengah makan ubat, tanya doktor dulu tau.'),
 S('ungu','INGAT','Ini suplemen','Bukan ubat',['vs@0:steto|Bukan ubat|caps|Suplemen'],'Ingat eh, ni suplemen makanan je. Bukan ubat.'),
 S('teal','SENANG','Tak payah bancuh','Telan dengan air',['vs@0:serbuk|Kena bancuh|caps|Telan je'],'Tak payah bancuh apa-apa. Telan je dengan air.'),
 S('ruang','SEMAK','Nombor MAL','Semak di laman NPRA',[f'{k}@270 happy r','cari@750,860,1.7'],'Nombor MAL ada kat kotak. Korang boleh semak sendiri.'),
][i]
def E(i,k): return [
 S('kuning','BEG KUNING','Tekan beg kuning','Tengok harga hari ni',[f'{k}@280 happy r','beg'],'Nak tengok harga? Tekan beg kuning kat bawah ni.'),
 S('coral','BEG KUNING','Link kat bawah','Tekan beg kuning',[f'{k}@280 happy wave','beg'],'Link dia aku dah letak. Tekan je beg kuning tu.'),
 S('teal','BEG KUNING','Berminat?','Tekan beg kuning',['bottle@330,1420,1.25','beg'],'Kalau berminat, tekan beg kuning, baca detail dia dulu.'),
 S('hijau','BEG KUNING','Simpan dulu pun boleh','Beg kuning kat bawah',[f'{k}@280 happy up','beg'],'Belum nak beli pun takpe. Tekan beg kuning, simpan dulu.'),
 S('biru','BEG KUNING','Banding harga dulu','Tekan beg kuning',[f'{k}@280 ok think','beg'],'Banding harga dulu, takde hal. Beg kuning ada kat bawah.'),
 S('ungu','BEG KUNING','Ada soalan?','Komen kat bawah',[f'{k}@280 happy wave','say@330,700:Tanya je!','beg'],'Ada soalan, komen je. Nak beli, tekan beg kuning.'),
][i]
R=[]
from santai import AB,C2,D2,E2
LEAD={}
def V(slug,k,a,b,c,d,e): 
    LEAD[len(R)+1]=k;v=[S(*a),S(*b),C(c,k),D(d,k),E(e,k)]
    if k[0] in 'wn':   # led by a woman: use the chattier lines
        for x,say in zip(v,(*AB[slug],C2[c],D2[d],E2[e])): x['say']=say
    R.append((slug,v))
H='SITUASI';I='TAHUKAH?'
V('lupa-makan','w1',('ruang',H,'Dah makan suplemen?','Alamak, lupa lagi!',['w1@270 mad hip','m1@810 wow shrug','say@270:Dah makan?','say@800:Lupa lagi!'],'[curious] Abang, dah makan suplemen? Alamak... lupa lagi!'),
 ('dapur','TIP','Letak tepi meja makan','Nampak, baru ingat',['m1@270 happy r','jar@760,900,1.4'],'Simpan dalam laci, memang la lupa. Letak tepi meja makan.'),0,0,0)
V('laci-penuh','w2',('bilik',H,'Laci penuh suplemen','Satu pun tak habis',['w2@280 sad think','laci@760,900,1.7'],'[sighs] Laci penuh suplemen, tapi satu pun tak pernah habis.'),
 ('ruang','TIP','Pilih satu dulu','Habiskan, baru beli lain',['w2@280 happy r','jar@760,900,1.5'],'Cuba pilih satu je dulu. Habiskan, baru fikir beli lain.'),1,1,2)
V('nenek-tanya','nek',('ruang',H,'Nenek tanya:','Benda ni apa?',['nek@270 wow hold','w3@810 happy r','say@280:Ni apa cu?'],'[curious] Nenek tanya, cu, benda dalam botol ni apa?'),
 ('ruang','JAWAB','Suplemen, nek','Bukan gula-gula',['nek@270 happy hold','w3@810 happy wave','say@790:Suplemen, nek','say@290:Oh, ingat gula!'],'[chuckles] Suplemen, nek. Bukan gula-gula tau!'),4,6,5)
V('sayur-tepi','m2',('ofis',H,'Lunch kat ofis','Sayur tolak tepi',['m2@280 happy hold','w1@820 mad r','plate@540,1130,1.1','say@800:Sayur tu?!'],'Siapa sini, bila lunch, sayur mesti tolak ke tepi? [chuckles] Mengaku.'),
 ('dapur','INGAT','Sayur tetap nombor 1','Suplemen tambahan je',['m2@280 ok r','veg@760,880,1.6'],'Sayur tetap kena makan. Suplemen tu, tambahan je.'),4,0,0)
V('packing-travel','w3',('bilik',H,'Packing nak travel','Apa yang selalu tinggal?',['w3@280 wow think','luggage@760,900,1.8'],'[curious] Bila packing nak travel, apa yang korang selalu tertinggal?'),
 ('jalan','TIP','Buat senarai','Tepek kat beg',['list@0,640:Charger|Ubat sendiri|Suplemen'],'Aku buat senarai. Charger, ubat sendiri, suplemen. Tepek kat beg.'),5,7,1)
V('malas-bancuh','m1',('dapur',H,'Malas nak bancuh','Shaker pun tak basuh',['m1@280 sad shrug','serbuk@760,880,1.8'],'[sighs] Jujur la, siapa malas nak bancuh serbuk pagi-pagi?'),
 ('dapur',H,'Shaker semalam','Masih dalam sinki',['m1@280 wow think','mikir@760,800:serbuk'],'Shaker semalam pun belum basuh lagi. [chuckles] Sama la kita.'),0,7,0)
V('pening-pilih','w1',('kedai',H,'Pening nak pilih','Semua nampak sama',['w1@280 sad think','rak@770,840,1.4'],'Pergi kedai nak beli suplemen, tengok rak... terus pening.'),
 ('kedai','TIP','Cek 3 benda','Baru masuk bakul',['list@0,640:Apa ramuan dia|Berapa sehari|Ada nombor MAL'],'Senang je. Cek ramuan, cek dos, cek nombor MAL.'),1,8,4)
V('berapa-lama','w2',('kuning','SOALAN','Satu botol','Tahan berapa lama?',['w2@280 ok think','q@770,760,1.3','jar@770,1100,1.1'],'Soalan paling ramai lupa tanya. Satu botol, tahan berapa lama?'),
 ('biru','KIRA','Bilangan ÷ sehari','Itu je kiranya',['w2@280 happy r','kira@770,860,1.6'],'Ambil jumlah kapsul, bahagi berapa biji sehari. Itu je.'),1,1,2)
V('sebelum-lepas','m2',('dapur','SOALAN','Sebelum atau lepas?','Bila nak makan suplemen',['m2@280 wow shrug','clock@760,700,1.5','plate@760,1060,1.2'],'[curious] Suplemen ni, makan sebelum makan ke, lepas makan?'),
 ('kedai','JAWAB','Ikut label','Setiap produk lain',['m2@280 happy r','label@760,860,1.9'],'Jawapan dia, ikut label. Sebab setiap produk lain-lain.'),0,0,1)
V('enam-kawan','w3',('ungu','TEKA','Teka berapa jenis?','Dalam sebiji kapsul',['caps@540,760,2.6','q@540,1120,1.2'],'[curious] Cuba teka, dalam sebiji kapsul ni, ada berapa jenis bakteria?'),
 ('coral','TEKA','Dua? Empat?','Salah!',['w3@280 happy shrug','say@300:Dua?','say@780,900:Empat?','cross@780,1120,1.2'],'Dua? Salah. Empat? [chuckles] Salah jugak.'),2,2,0)
V('bakteria-jahat','w1',('hijau','MITOS','Semua bakteria jahat?','Tak betul!',['bugr@300,860,2.2','bug@780,860,2.2'],'Ramai ingat, semua bakteria tu jahat. Sebenarnya tak.'),
 ('dapur',I,'Contoh: yogurt','Bakteria yang tolong buat',['w1@280 happy r','yog@770,740,2.2','bug@770,1050,1.3'],'Yogurt yang korang makan tu pun, bakteria yang tolong buat.'),2,6,5)
V('inulin-apa','m1',('biru','SOALAN','Inulin tu apa?','Bukan insulin tau',['m1@280 wow think','q@770,820,1.8'],'[curious] Inulin tu apa? Eh, bukan insulin tau. Lain!'),
 ('dapur',I,'Sejenis serat','Bawang dan pisang ada',['onion@300,800,2','banana@770,800,2'],'Inulin ni sejenis serat. Dalam bawang dengan pisang pun ada.'),4,2,2)
V('kulit-kapsul','w3',('teal','SOALAN','Kulit kapsul','Diperbuat dari apa?',['w3@280 ok think','caps@770,820,2.2'],'Pernah terfikir tak, kulit kapsul tu dibuat dari apa?'),
 ('kedai',I,'Ada dua jenis','Gelatin atau sayuran',['vs@1:caps|Gelatin|leaf|Sayuran'],'Ada yang gelatin, ada yang jenis sayuran. Kena baca label.'),0,3,4)
V('hadiah-mak','w1',('ruang',H,'Nak bagi mak suplemen?','Tanya ni dulu',['w1@270 happy hold','nek@810 happy up','gift@540,1130,1.2'],'Nak hadiahkan mak suplemen? Kejap, tanya dia satu benda dulu.'),
 ('ruang','PENTING','Mak makan ubat apa?','Bawa label jumpa farmasi',['w1@270 ok r','nek@810 ok think','say@280:Mak ada ubat?'],'Mak ada makan ubat apa-apa? Kalau ada, tunjuk label kat ahli farmasi.'),3,4,3)
V('beli-satu','m2',('kedai','TIP','Jangan borong dulu','Cuba satu botol je',['m2@280 mad hip','jar@660,1080,1','jar@860,1080,1','jar@760,800,1','cross@760,640,1'],'First time nak cuba? Jangan terus borong sepuluh botol.'),
 ('ruang','TIP','Satu dulu','Tengok ngam ke tak',['m2@280 happy r','jar@760,900,1.6'],'Ambil satu dulu. Tengok ngam ke tak dengan rutin korang.'),1,1,0)
V('baca-review','w2',('bilik','TIP','Baca review dulu','Jangan tengok bintang je',['w2@280 ok think','hp@770,860,1.8'],'Sebelum beli online, korang baca review tak? Ke tengok bintang je?'),
 ('ungu','TIP','Cari review bergambar','Lebih mudah percaya',['w2@280 happy r','star@760,720,1.6','hp@760,1060,1.2'],'Cari yang ada gambar, yang cerita pengalaman betul-betul.'),3,8,4)
V('kos-sehari','m1',('kuning','JIMAT','Mahal ke murah?','Kira kos sehari',['m1@280 ok think','coin@760,860,1.6'],'Nak tahu suplemen tu mahal ke murah? Jangan tengok harga botol.'),
 ('biru','KIRA','Harga ÷ 30','Baru nampak betul',['m1@280 happy r','kira@760,860,1.7'],'Ambil harga, bahagi tiga puluh hari. Baru nampak kos sehari.'),1,1,0)
V('member-tanya','w3',('ruang',H,'Kawan minta link','Kali ke-10 dah',['w3@270 happy hold','w1@810 happy r','say@800:Link mana?','say@280:Kejap!'],'[chuckles] Kawan aku tanya, mana link? Kejap, aku letak kat sini.'),
 ('bilik',H,'Senang cari','Tak payah scroll chat',['w3@280 happy r','hp@770,860,1.8'],'Senang sikit, tak payah scroll chat cari link lama.'),5,0,1)
V('pagi-kelam','m2',('bilik',H,'Pagi kelam-kabut','Alarm dah 5 kali',['m2@280 wow up','alarm@770,820,1.7'],'Alarm dah lima kali bunyi, baru nak bangun. Siapa macam ni?'),
 ('jalan','TIP','Pilih waktu tenang','Tak semestinya pagi',['m2@280 happy r','plate@770,880,1.5'],'Suplemen tak semestinya pagi. Pilih waktu makan yang paling tenang.'),0,0,2)
V('lepas-dinner','w1',('malam',H,'Dinner dah settle','Ada satu lagi',['w1@270 happy hold','m1@810 happy rest','plate@540,1130,1.1'],'Dinner dah settle, pinggan dah angkat. Eh, ada satu benda lagi.'),
 ('malam','TIP','Tumpang tabiat lama','Lepas makan, terus ambil',['w1@280 happy r','jar@770,900,1.4'],'Tumpangkan dengan tabiat yang dah ada. Baru senang istiqamah.'),3,0,3)
V('bukan-ganti-sayur','nek',('dapur','INGAT','Ganti sayur?','Tak boleh!',['nek@270 mad hip','m2@810 sad shrug','say@270:Mana sayur?'],'Dah makan suplemen, tak payah makan sayur? Eh, mana boleh!'),
 ('dapur','INGAT','Pinggan dulu','Suplemen kemudian',['nek@280 happy r','veg@760,880,1.7'],'Pinggan kena betul dulu. Suplemen tu datang kemudian.'),4,6,2)
V('waktu-puasa','w2',('malam','SOALAN','Kalau tengah puasa?','Bila nak makan',['w2@280 ok think','clock@770,820,1.7'],'[curious] Kalau tengah puasa, suplemen ni nak makan bila?'),
 ('malam','JAWAB','Lepas berbuka','Atau lepas sahur',['list@0,680:Lepas berbuka|Lepas sahur|Pilih satu je'],'Lepas berbuka boleh, lepas sahur pun boleh. Pilih satu je.'),0,0,1)
V('jauh-dari-anak','w3',('ruang','PENTING','Ada anak kecil?','Simpan tinggi sikit',['w3@280 wow r','toy@640,1200,1','jar@830,900,1.2'],'Rumah ada anak kecil? Suplemen jangan letak merata-rata.'),
 ('dapur','PENTING','Bukan gula-gula','Simpan dalam kabinet',['w3@280 ok r','rak@770,840,1.4'],'Budak nampak macam gula-gula. Simpan tinggi, dalam kabinet.'),3,0,3)
V('ibu-mengandung','w1',('hijau','PENTING','Mengandung?','Jangan beli dulu',['w1@280 ok hold','steto@770,840,1.7'],'Kalau tengah mengandung atau menyusu, jangan tekan beli dulu.'),
 ('ofis','PENTING','Tanya doktor','Tunjuk label dia',['w1@280 happy r','label@770,860,1.9'],'Snap gambar label, tunjuk kat doktor masa check up.'),3,4,3)
V('reminder-fon','m1',('ofis','TIP','Selalu lupa?','Guna fon je',['m1@280 sad think','bell@770,860,1.8'],'Lupa makan suplemen? Fon kat tangan tu, guna la.'),
 ('ruang','TIP','Set reminder','Lepas waktu makan',['m1@280 happy r','alarm@770,840,1.7'],'Set reminder, lepas waktu makan. Settle.'),0,1,0)
V('cek-mal','w2',('kedai','SEMAK','Jangan beli dulu!','Cek nombor ni',['w2@280 mad hip','cari@770,860,1.8'],'Jangan beli suplemen lagi, selagi tak cek nombor ni.'),
 ('ruang','SEMAK','Nombor MAL','Ada pada kotak',['w2@280 happy r','kotak@770,1300,1.7'],'Nombor MAL. Cari kat kotak, lepas tu semak kat laman N.P.R.A.'),3,4,4)
V('parcel-sampai','w3',('ruang',H,'Parcel dah sampai!','Jangan terus makan',['w3@280 happy up','parcel@770,900,1.7'],'[cheerful] Yeay, parcel sampai! Eh kejap, jangan terus makan.'),
 ('ruang','SEMAK','Cek 3 benda dulu','Sebelum buka',['list@0,640:Tarikh luput|Seal elok|Scan hologram'],'Cek tarikh luput, cek seal, scan hologram dia dulu.'),3,0,2)
V('cek-seal','m2',('teal','SEMAK','Buka penutup','Tengok ni dulu',['m2@280 ok think','seal@770,880,1.8'],'Bila buka penutup botol, benda pertama kena tengok apa?'),
 ('kuning','SEMAK','Seal kena elok','Koyak? Jangan makan',['vs@0:cross|Koyak|seal|Elok'],'Seal dia. Kalau dah koyak atau terbuka, jangan makan.'),3,4,1)
V('nama-kedai','w1',('biru','SEMAK','Sebelum bayar','Tengok nama kedai',['w1@280 ok think','hp@770,860,1.8'],'Sebelum tekan bayar, korang tengok tak nama kedai dia?'),
 ('kedai','SEMAK','Cek 3 benda','Baru bayar',['list@0,640:Nama kedai|Rating kedai|Polisi pulangan'],'Tengok nama kedai, rating, dengan polisi pulangan dia.'),5,8,2)
V('gaji-masuk','m1',('jalan',H,'Gaji dah masuk!','Lima minit lepas tu...',['m1@280 happy up','coin@770,840,1.6'],'[cheerful] Gaji dah masuk! Lima minit lepas tu... [sighs] habis.'),
 ('ruang','TIP','Asingkan dulu','Bil, makan, baru lain',['list@0,640:Bil rumah|Barang dapur|Baru yang lain'],'Bayar bil dulu, barang dapur dulu. Lebih, baru beli benda lain.'),1,1,4)
V('siapa-makan','w2',('dapur',H,'Siapa makan kapsul aku?','Tinggal separuh!',['w2@270 mad hip','m1@810 wow shrug','say@270:Siapa makan?!','say@800:Bukan saya!'],'Eh! Siapa makan kapsul aku? Semalam banyak lagi!'),
 ('dapur','TIP','Seorang satu botol','Senang kira',['w2@270 happy r','m1@810 happy l','jar@540,1000,1'],'[chuckles] Nak aman, seorang satu botol. Senang kira.'),1,1,0)
V('housemate','w3',('bilik',H,'Duduk rumah sewa','Semua barang hilang',['w3@270 sad think','w1@810 happy rest','say@280:Mana barang aku?'],'Duduk rumah sewa ni, barang memang suka hilang sendiri.'),
 ('bilik','TIP','Tulis nama','Tampal kat botol',['w3@280 happy r','jar@770,900,1.6'],'Tulis nama, tampal kat botol. Confirm orang segan. [chuckles]'),5,7,5)
V('atuk-ulam','atuk',('taman',H,'Atuk kata:','Dulu makan ulam je',['atuk@270 happy r','m2@810 happy hold','leaf@540,1080,1.3','say@280:Ulam je!'],'Atuk aku kata, dulu takde suplemen. Ulam je hari-hari.'),
 ('taman','INGAT','Betul tu, tuk','Makanan tetap utama',['atuk@270 happy hold','m2@810 happy up','veg@540,1130,1'],'Betul la tu. Makanan sebenar tetap nombor satu. Ni tambahan.'),4,2,2)
V('gym-bro','m2',('teal',H,'Gym bro','Protein je hari-hari',['m2@280 happy up','dumb@770,860,1.6'],'Gym bro, protein cukup dah. Tapi sayur, bila kali terakhir makan?'),
 ('dapur','INGAT','Jangan lupa serat','Sayur, buah, bijirin',['veg@300,820,1.4','banana@780,740,1.7','oat@780,1080,1.6'],'Sayur, buah, bijirin. Tu pun kena masuk dalam pinggan.'),4,2,0)
V('budak-hostel','m1',('bilik',H,'Hujung bulan hostel','Mi segera lagi',['m1@280 sad hold','maggi@770,900,1.7'],'[sighs] Hujung bulan kat hostel. Menu malam ni... mi segera lagi.'),
 ('bilik','TIP','Tambah telur, sayur','Murah je pun',['m1@280 happy r','maggi@770,960,1.5','leaf@700,680,1','leaf@850,680,1'],'Tambah telur, campak sayur sikit. Murah, tapi lagi elok.'),1,6,3)
V('wfh-snek','w1',('ofis',H,'WFH hari ni','Dapur dekat sangat',['w1@280 happy hold','laptop@800,1070,1.5'],'Bila kerja dari rumah, meja ke dapur... tiga langkah je.'),
 ('dapur','TIP','Letak air atas meja','Bukan keropok',['vs@0:maggi|Snek je|glass|Air kosong'],'Cuba letak air kosong atas meja. Bukan keropok sebalang.'),0,7,1)
V('atas-jalan','m2',('jalan',H,'Hidup atas jalan','Makan tak tentu masa',['m2@280 ok hold','car@760,1250,1.9'],'Yang kerja atas jalan ni, waktu makan memang tak tentu.'),
 ('jalan','PENTING','Jangan tinggal','Dalam kereta panas',['m2@280 mad hip','car@760,1250,1.9','jar@770,880,1'],'Tapi suplemen, jangan tinggal dalam kereta. Panas!'),5,0,2)
V('pergi-kenduri','w2',('taman',H,'Pergi kenduri','Pinggan jadi gunung',['w2@270 happy hold','m1@810 happy hold','plate@540,1130,1.3'],'[chuckles] Pergi kenduri, nasi satu gunung. Lepas tu tambah lagi.'),
 ('taman','TIP','Ambil sikit dulu','Acar pun ambil',['w2@280 happy r','veg@770,900,1.6'],'Ambil sikit dulu, sayur dengan acar tu ambil la sekali.'),0,0,5)
V('buffet','m1',('malam',H,'Buffet RM50','Kena balik modal!',['m1@280 happy up','coin@770,700,1.2','plate@770,1060,1.4'],'Bayar buffet lima puluh ringgit, mesti nak balik modal kan?'),
 ('malam','TIP','Makan perlahan','Nikmati je',['m1@280 happy hold','clock@770,840,1.6'],'Relaks. Makan perlahan, nikmati. Buffet tak lari.'),1,1,0)
V('geng-kopi','w3',('ofis',H,'Kopi ke-3 hari ni','Air kosong? Belum',['w3@280 happy hold','kopi@770,880,1.8'],'Kopi dah masuk cawan ketiga. Air kosong? [chuckles] Belum lagi.'),
 ('ofis','TIP','Selang-seli','Kopi, lepas tu air',['kopi@300,860,1.7','glass@780,860,1.8'],'Cuba selang-seli. Satu kopi, satu air kosong.'),0,7,1)
V('tiga-soalan','w1',('ungu','TIP','3 soalan','Sebelum beli suplemen',['w1@280 ok r','big@770,860:3|soalan'],'Tiga soalan kena jawab, sebelum beli apa-apa suplemen.'),
 ('kedai','TIP','Jawab ni dulu','Jujur dengan diri',['list@0,640:Aku perlu ke?|Boleh istiqamah?|Muat bajet?'],'Aku perlu ke? Boleh istiqamah ke? Muat bajet ke?'),3,4,4)
V('kuiz-betul-salah','m2',('kuning','KUIZ','Betul atau salah?','Suplemen = ubat',['m2@280 ok think','tick@660,860,1.5','cross@880,860,1.5'],'[curious] Kuiz. Suplemen tu sama macam ubat. Betul ke salah?'),
 ('coral','JAWAB','Salah!','Tak sama tau',['m2@280 happy up','cross@770,860,2.6'],'Salah! Kalau sakit, jumpa doktor. Jangan harap suplemen.'),5,2,5)
V('pov-kapsul','w2',('teal','POV','Hai, aku kapsul','Duduk dalam gelap',['caps@540,820,3','say@540,640:Hai korang!'],'[cheerful] Hai, aku kapsul. Duduk dalam botol kaca, gelap gelita.'),
 ('biru','POV','Adik-beradik aku','Ada 30 semuanya',['grid'],'Adik-beradik aku ramai. Tiga puluh orang, satu botol. [chuckles]'),4,0,0)
V('shift-kerja','w3',('coral','KENALKAN','Geng 6 sekawan','Nama pun susah sebut',['bugs'],'Kenalkan, geng enam sekawan. Nama saintifik dia, [chuckles] susah nak sebut.'),
 ('hijau','KENALKAN','Ada pada label','Cuba baca kuat-kuat',['w3@280 wow think','label@770,860,1.9'],'Tak percaya? Cuba baca label dia kuat-kuat. Terbelit lidah.'),3,2,5)
V('cabaran-30','m1',('ungu','CABARAN','Cabaran 30 hari','Berani tak?',['m1@280 happy up','cal@770,860,1.9'],'Cabaran tiga puluh hari. Satu tabiat kecil je. Berani tak?'),
 ('kuning','CABARAN','Pilih satu je','Tanda setiap hari',['list@0,640:Minum air cukup|Sayur setiap hari|Jalan 15 minit'],'Minum air cukup, makan sayur, atau jalan lima belas minit. Pilih satu.'),1,1,3)
V('baru-nak-mula','w1',('taman','MULA','Baru nak jaga makan?','Mula kecil je',['w1@280 happy hold','veg@770,900,1.6'],'Baru nak mula jaga makan? Jangan ubah semua sekali gus.'),
 ('taman','MULA','Ikut turutan','Satu-satu',['list@0,640:Air kosong dulu|Tambah sayur|Suplemen kalau perlu'],'Air kosong dulu, lepas tu tambah sayur. Suplemen, kalau perlu.'),0,6,2)
V('abang-skeptik','m2',('ruang',H,'Abang aku skeptik','Semua dia tak percaya',['m2@270 mad hip','w3@810 happy r','say@270:Betul ke ni?'],'Abang aku ni, semua benda dia tak percaya. Betul ke ni, katanya.'),
 ('ruang','TIP','Bagus la macam tu','Soal dulu, baru beli',['m2@270 ok think','w3@810 happy hold','mikir@620,680:label'],'Bagus la macam tu. Soal dulu, baca label dulu, baru beli.'),3,8,4)
V('ringkas-20-saat','w2',('kuning','RINGKAS','20 saat je','Semua kena tahu',['w2@280 happy r','clock@770,840,1.8'],'Bagi aku dua puluh saat. Aku cerita semua, laju-laju.'),
 ('teal','RINGKAS','30 kapsul','Sebiji sehari, lepas makan',['list@0,640:30 kapsul sebotol|Sebiji sehari|Lepas makan'],'Tiga puluh kapsul, sebiji sehari, lepas makan. Dah.'),4,5,1)
V('peti-ais','w1',('dapur','SOALAN','Simpan dalam peti ais?','Ke atas meja je?',['w1@280 wow think','jar@770,900,1.6'],'[curious] Suplemen ni, kena simpan dalam peti ais ke, atas meja je?'),
 ('kedai','JAWAB','Tengok label','Cari "Storage"',['w1@280 happy r','label@760,860,1.9','mag@830,980,1'],'Tengok label, cari perkataan storage. Ikut je apa dia tulis.'),1,3,0)
from racun import N
for i in sorted(N):   # sales rewrites replace the older script with the same number; 50 is new
    if i>len(R): R.append(None)
    R[i-1]=(N[i][0],N[i][2]);LEAD[i]=N[i][1]
from laki import laki
for i in range(1,51): sl,LEAD[i],v=laki(i,R[i-1][0],LEAD[i],R[i-1][1]);R[i-1]=(sl,v)
assert len(R)==50 and len({r[0] for r in R})==50,len(R)
if __name__=='__main__':
    import json
    n=[sum(len(s['say']) for s in v)+8 for _,v in R];print('chars total',sum(n),'avg',sum(n)/50,'max',max(n))
    # preview specs with evenly spaced scenes
    json.dump([dict(id=i+1,slug=s,sc=v,st=[0,4,8,12,16,20.5],cap=[dict(a=k*4+1,b=k*4+4,w=[dict(t='contoh',a=k*4+1),dict(t='sari',a=k*4+2),dict(t='kata',a=k*4+3)]) for k in range(5)]) for i,(s,v) in enumerate(R)],open('prev.json','w'))
