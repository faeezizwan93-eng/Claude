# 29 sales scripts, all led by a woman (voice: Aisyah). Each: hook -> pain -> product as the easy option -> proof from the label -> matched call to action.
# Rules: label facts only. No treatment or body claims, no invented testimonials, prices or scarcity.
def S(b,g,t,s,v,say): return dict(b=b,g=g,t=t,s=s,v=v,say=say)
def P(k,t,s,say,n=0): return S(*[('teal','PRODUK',t,s,[f'{k}@280 happy r','bottle@770']),('kuning','PRODUK',t,s,['bottle@330,1420,1.3','big@780,820:30|kapsul','caps@780,1200,1.3']),('coral','PRODUK',t,s,['bugs@1','bottle@540,1410,.55']),('biru','PRODUK',t,s,['kotak@300','bottle@760']),('ungu','PRODUK',t,s,['bottle@300,1400,1.3','bug@760,740,1.7','leaf@760,1120,1.5'])][n],say)
def B(b,k,t,s,say,m='happy r'): return S(b,'BEG KUNING',t,s,[f'{k}@280 {m}','beg'],say)
N={}
def V(i,slug,k,*sc): assert len(sc)==5 and i not in N;N[i]=(slug,k,list(sc))
H='SITUASI'
V(2,'beli-tak-habis','w2',
 S('bilik',H,'Berapa botol tak habis?','Mengaku je',['w2@280 wow think','laci@760,900,1.7'],'[curious] Jujur eh. Berapa botol suplemen kat rumah tu, yang tak habis?'),
 S('dapur','SEBAB','Leceh sangat','Tu yang berhenti',['list@0,640:!Kena bancuh|!3 kali sehari|!Asyik lupa'],'[sighs] Selalunya sebab leceh. Nak bancuh la, tiga kali sehari la.'),
 P('w2','Sebiji je sehari','Infinity Probiotics Plus','Yang ni, sebiji je sehari. Infinity Probiotics Plus.'),
 S('kuning','KIRA','30 kapsul = 30 hari','Habis, baru fikir',['grid'],'Sebotol tiga puluh kapsul. Habis sebulan, baru fikir nak sambung ke tak.'),
 B('hijau','w2','Janji habiskan?','Tekan beg kuning','[cheerful] Kalau janji nak habiskan, haa, baru tekan beg kuning tu.','happy up'))
V(5,'mamak-tengah-malam','w3',
 S('malam',H,'12 malam, kat mamak','Angkat tangan!',['w3@280 happy up','maggi@770,960,1.5'],'[laughs] Siapa pukul dua belas malam, still lepak mamak? Angkat tangan!'),
 S('malam',H,'Yang hijau mana?','Daun kari je',['w3@280 wow shrug','plate@770,900,1.4','leaf@770,640,1'],'Roti canai, teh tarik, mi goreng. Yang hijau? [chuckles] Daun kari je.'),
 P('w3','Bakteria baik + inulin','Infinity Probiotics Plus','Ni Infinity Probiotics Plus. Bakteria baik, campur inulin, sejenis serat.',4),
 S('dapur','INGAT','Bukan ganti sayur','Tambahan je',['w3@280 happy r','veg@760,880,1.6'],'Dia tak ganti sayur, eh. Sayur kena makan jugak. Yang ni tambahan.'),
 B('kuning','w3','Geng mamak, sini','Tekan beg kuning','[cheerful] Geng mamak, nak tengok detail dia, tekan beg kuning kat bawah.'))
V(7,'ibu-makan-last','w1',
 S('dapur',H,'Ibu makan last','Berdiri tepi sinki',['w1@280 sad hold','plate@770,960,1.3'],'[sighs] Anak dah makan. Suami dah makan. Ibu? Makan berdiri je.'),
 S('ruang',H,'Semua orang dijaga','Diri sendiri?',['w1@280 sad think','toy@770,980,1.3'],'Semua orang ibu ingat. Diri sendiri jugak yang selalu last.'),
 P('w1','Satu rutin untuk ibu','Infinity Probiotics Plus','Kalau nak satu rutin yang senang, ni ha. Infinity Probiotics Plus.'),
 S('hijau','CARA MAKAN','Sebiji, lepas makan','Hamil, menyusu? Tanya doktor',['caps@300,820,1.8','steto@770,840,1.5'],'Sebiji sehari, lepas makan. Tapi kalau hamil ke, menyusu ke, tanya doktor dulu.'),
 B('coral','w1','Masukkan troli dulu','Beg kuning kat bawah','[cheerful] Ibu, masukkan troli dulu. Tekan beg kuning kat bawah ni.','happy wave'))
V(8,'kopi-lawan-suplemen','w2',
 S('kuning','KIRA','Kopi: tap je','Suplemen: fikir 3 malam',['w2@280 wow shrug','kopi@770,880,1.8'],'[chuckles] Kopi mahal, laju je tap. Suplemen, fikir sampai tiga malam.'),
 S('biru','KIRA','Harga ÷ 30','Kos sehari',['w2@280 happy r','kira@770,860,1.6'],'Cuba kira macam ni. Harga sebotol, bahagi tiga puluh hari.'),
 P('w2','30 kapsul','Infinity Probiotics Plus','Infinity Probiotics Plus ni tiga puluh kapsul. Sebiji sehari, cukup sebulan.',1),
 S('ungu','BANDING','Banding sendiri','Berbaloi ke tak?',['vs@1:kopi|Kopi sehari|caps|Kapsul sehari'],'Lepas tu, banding dengan kopi sehari korang. Korang la yang decide.'),
 B('kuning','w2','Kira sekarang','Harga di beg kuning','[cheerful] Harga hari ni ada kat beg kuning. Tekan, kira sekarang.'))
V(10,'95-peratus','w3',
 S('coral','FAKTA','95% orang dewasa','Tak cukup buah dan sayur',['w3@280 wow r','big@770,860:95%|NHMS 2023'],'[surprised] Sembilan puluh lima peratus orang dewasa Malaysia, tak cukup buah dengan sayur!'),
 S('dapur','FAKTA','Saranan: 5 hidangan','Purata kita: 2 je',['vs@0:plate|2 hidangan|veg|5 hidangan'],'Kena lima hidangan sehari. Purata kita? [sighs] Dua je.'),
 S('taman','MULA','Mula dari pinggan','Suplemen bukan ganti',['w3@280 happy r','veg@770,900,1.6'],'So mula dari pinggan dulu. Suplemen tak boleh ganti sayur.'),
 P('w3','Kalau nak tambahan','Infinity Probiotics Plus','Kalau nak tambahan, ni Infinity Probiotics Plus. Enam jenis bakteria baik.',2),
 B('hijau','w3','Tambah sayur, lepas tu','Tengok beg kuning','[cheerful] Tambah sayur hari ni, lepas tu baru tengok beg kuning.','happy up'))
V(11,'jangan-beli-kalau','w1',
 S('coral','STOP','Jangan beli ni!','Kalau korang nak...',['w1@280 mad hip','bottle@770'],'[serious] Jangan beli benda ni, kalau korang harap magik.'),
 S('kuning','STOP','Ini bukan','Jangan salah harap',['list@0,640:!Bukan ubat|!Bukan ganti sayur|!Bukan magik'],'Ni bukan ubat. Bukan ganti sayur. Bukan jugak magik.'),
 P('w1','Suplemen makanan','Infinity Probiotics Plus','Infinity Probiotics Plus ni suplemen makanan. Enam bakteria baik, dengan inulin.',4),
 S('dapur','NGAM KALAU','Nak rutin senang','Sebiji, lepas makan',['w1@280 happy r','plate@760,900,1.4','caps@760,640,1.2'],'Tapi kalau korang nak rutin yang senang, sebiji sehari, haa, tu baru ngam.'),
 B('teal','w1','Masih nak?','Tekan beg kuning','[chuckles] Masih nak jugak? Okay, tekan la beg kuning tu.','happy wave'))
V(13,'tak-suka-sayur','w3',
 S('ofis',H,'Asingkan sayur','Satu-satu!',['w3@280 mad think','veg@770,960,1.4'],'[laughs] Korang jenis yang kutip taugeh satu-satu, letak tepi pinggan tu?'),
 S('dapur','TIP','Mula dengan satu','Yang korang boleh telan',['onion@300,800,1.7','banana@770,800,1.9'],'Takpe, mula dengan satu je dulu. Pisang pun kira tau.'),
 P('w3','Inulin, sejenis serat','Infinity Probiotics Plus','Yang ni pulak Infinity Probiotics Plus. Ada bakteria baik, ada inulin.',4),
 S('hijau','RAMUAN','Inulin 100 mg','Sikit je, sayur tetap kena',['leaf@330,760,2','onion@740,760,1.7','big@540,1130:100|mg inulin'],'Inulin dia seratus miligram. Jadi sayur tetap kena makan, jangan nak escape.'),
 B('biru','w3','Tag si taugeh','Link di beg kuning','[cheerful] Tag kawan kutip taugeh tu. Detail ada kat beg kuning.','happy wave'))
V(14,'serbuk-bergumpal','w1',
 S('dapur',H,'Serbuk bergumpal','Goncang, tumpah!',['w1@280 mad up','serbuk@770,880,1.8'],'[annoyed] Bancuh serbuk, bergumpal. Goncang kuat sikit... tumpah pulak!'),
 S('dapur',H,'Shaker berlonggok','Baru pukul 7 pagi',['w1@280 sad think','mikir@760,800:serbuk'],'[sighs] Dah tu, shaker kena basuh lagi. Baru pukul tujuh pagi tau.'),
 P('w1','Kapsul je','Infinity Probiotics Plus','Sebab tu ada orang pilih kapsul. Macam Infinity Probiotics Plus ni.'),
 S('teal','SENANG','Takde drama','Telan dengan air',['vs@0:serbuk|Bancuh, basuh|caps|Telan je'],'Buka, telan dengan air, siap. Takde shaker, takde drama.'),
 B('kuning','w1','Penat basuh shaker?','Tekan beg kuning','[cheerful] Dah penat basuh shaker? Tekan beg kuning kat bawah.'))
V(16,'takut-kena-tipu','w2',
 S('bilik',H,'Takut kena tipu?','Beli suplemen online',['w2@280 wow think','hp@770,860,1.8'],'Nak beli suplemen online, tapi takut kena tipu? Aku faham sangat.'),
 S('kedai','SEMAK','Cek 3 benda','Sebelum bayar',['list@0,640:Nombor MAL|Nama kedai|Hologram kotak'],'Cek tiga benda. Nombor MAL, nama kedai, dengan hologram kat kotak.'),
 P('w2','Jangan percaya aku','Cek sendiri','Infinity Probiotics Plus ni pun sama. Jangan percaya aku, cek sendiri.',3),
 S('ruang','SEMAK','Nombor MAL','Semak dengan NPRA',['w2@280 happy r','cari@770,860,1.8'],'Nombor MAL ada kat kotak tu. Korang boleh semak sendiri dengan N.P.R.A.'),
 B('teal','w2','Tengok kedai dia','Baca review dulu','[cheerful] Kedai dia ada kat beg kuning. Baca review dulu, baru beli.'))
V(18,'botol-atas-meja','w3',
 S('ofis',H,'Botol apa tu?','Atas meja kerja',['w3@270 happy hold','w1@810 wow r','say@800:Apa tu?'],'[curious] Eh, botol apa atas meja kau tu? Dari semalam aku nampak.'),
 S('ofis',H,'Ingat gula-gula','Nyaris minta sebiji',['w3@270 happy l','w1@810 happy hold','say@280:Bukan gula!'],'[laughs] Dia ingat gula-gula! Nyaris nak minta sebiji.'),
 P('w3','Infinity Probiotics Plus','Suplemen makanan','Ni suplemen la. Infinity Probiotics Plus, tiga puluh kapsul sebotol.',1),
 S('ofis','TIP','Letak depan mata','Baru tak lupa',['w3@280 happy r','laptop@800,1070,1.4','jar@790,860,.8'],'Aku letak depan mata, sebab kalau dalam laci, confirm lupa.'),
 B('coral','w3','Nah, link dia','Tekan beg kuning','[cheerful] Nak tahu detail? Nah, tekan beg kuning tu.','happy wave'))
V(20,'me-time-ibu','w1',
 S('malam',H,'Anak dah tidur','Akhirnya!',['w1@280 happy up','clock@770,820,1.6'],'[whispers] Anak dah tidur... [sighs] Akhirnya. Masa aku!'),
 S('malam','ME TIME','5 minit je','Untuk diri sendiri',['w1@280 happy hold','glass@770,900,1.7'],'Lima minit je pun. Duduk, minum air, tarik nafas.'),
 P('w1','Selit satu rutin','Infinity Probiotics Plus','Selit satu rutin kecil kat situ. Infinity Probiotics Plus, bentuk kapsul.'),
 S('malam','CARA MAKAN','Lepas makan malam','Sebiji, siap',['w1@280 happy r','plate@760,960,1.3','caps@760,700,1.2'],'Lepas makan malam, sebiji. Siap, boleh sambung drama. [chuckles]'),
 B('ungu','w1','Ibu-ibu, tengok ni','Tekan beg kuning','[cheerful] Sementara anak tidur ni, tekan la beg kuning tu.'))
V(21,'nenek-tegur','nek',
 S('ruang',H,'Nenek nak tegur','Dengar sini',['nek@270 mad hip','m1@810 sad shrug','say@270:Mana sayur?'],'[annoyed] Nenek nak tegur sikit. Korang ni, makan sayur ke tak?'),
 S('ruang',H,'Fon ingat cas','Makan? Ikut suka',['nek@280 mad r','cas@770,860,1.7'],'Telefon tu, ingat pulak nak cas. Makan sendiri, ikut suka hati.'),
 P('nek','Cucu tunjuk ni','Infinity Probiotics Plus','Cucu nenek tunjuk yang ni. Infinity Probiotics Plus. Suplemen, katanya.'),
 S('dapur','PESAN NENEK','Sayur nombor satu','Ni tambahan je',['nek@280 ok r','veg@760,880,1.6'],'Nenek pesan, sayur tetap nombor satu. Yang ni, tambahan je.'),
 B('kuning','nek','Nenek pun reti','Tekan beg kuning','[laughs] Nak tengok, tekan beg kuning tu. Nenek pun reti!','happy wave'))
V(22,'scroll-1-pagi','w2',
 S('malam',H,'Scroll 1 pagi','5 barang masuk troli',['w2@280 wow hold','hp@770,860,1.8'],'[laughs] Scroll pukul satu pagi, sedar-sedar, lima barang dalam troli.'),
 S('ungu','TAPIS','3 soalan dulu','Baru checkout',['list@0,640:#Perlu ke?|#Habis guna ke?|#Muat bajet ke?'],'Okay, tapis. Perlu ke? Habis guna ke? Muat bajet ke?'),
 P('w2','Yang ni detail dia','Infinity Probiotics Plus','Yang ni senang nak tapis. Infinity Probiotics Plus, tiga puluh kapsul.',1),
 S('kuning','KIRA','Sebiji sehari','Cukup sebulan',['grid'],'Sebiji sehari, cukup sebulan. Boleh kira terus muat bajet ke tak.'),
 B('hijau','w2','Lulus tapisan?','Tekan beg kuning','[cheerful] Lulus tiga soalan tu? Haa, baru tekan beg kuning.','happy up'))
V(23,'balik-kampung','w3',
 S('jalan',H,'Balik kampung','Rutin terus hilang',['w3@280 happy hold','luggage@770,980,1.7'],'[cheerful] Balik kampung! Makan sedap non-stop... rutin pun hilang.'),
 S('bilik','TIP','Bawa yang senang','Beg dah penuh',['vs@0:serbuk|Shaker, serbuk|caps|Kapsul je'],'Beg dah penuh dengan baju. Siapa nak angkut shaker lagi?'),
 P('w3','Muat dalam beg','Infinity Probiotics Plus','Sebotol je muat dalam beg. Infinity Probiotics Plus, bentuk kapsul.'),
 S('jalan','PENTING','Jangan tinggal','Dalam kereta panas',['w3@280 mad hip','car@760,1250,1.9','jar@770,880,1'],'Tapi jangan tinggal dalam kereta tau. Panas! Bawa masuk rumah.'),
 B('biru','w3','Sebelum balik','Tekan beg kuning','Nak sampai sebelum balik kampung? Tekan beg kuning, cek tarikh penghantaran.','ok think'))
V(24,'suami-pilih-telur','w1',
 S('dapur',H,'Suami pilih telur','Sayur? Kenyang dah',['w1@270 mad hip','m1@810 happy shrug','say@270:Sayur?','say@800:Kenyang dah'],'[annoyed] Aku masak sayur, dia ambil telur. Bila tanya, kenyang katanya!'),
 S('dapur','TIP','Potong halus-halus','Campur dalam telur',['w1@280 happy r','veg@770,900,1.6'],'[chuckles] Aku potong halus-halus, campur dalam telur tu. Habis pulak dia.'),
 P('w1','Suplemen pun ada','Infinity Probiotics Plus','Suplemen pun ada kat meja. Infinity Probiotics Plus, enam bakteria baik.',2),
 S('kuning','KIRA','Berdua? 15 hari','Seorang sebiji sehari',['grid'],'Kalau berdua, kira betul-betul. Sebotol tu tahan lima belas hari je.'),
 B('coral','w1','Untuk berdua','Tekan beg kuning','[cheerful] Tag suami korang. Lepas tu, tekan beg kuning.','happy wave'))
V(26,'baca-label-laju','w2',
 S('kedai','LABEL','Tak faham label?','Jom baca sekali',['w2@280 wow think','label@770,860,1.9'],'Kalau tak faham label, jangan beli lagi. Jom, kita baca sekali.'),
 S('coral','LABEL','6 nama panjang ni','Bakteria baik',['bugs'],'Enam nama panjang ni? [chuckles] Haa, tu nama bakteria baik dia.'),
 S('hijau','LABEL','Inulin 100 mg','Sejenis serat',['leaf@330,760,2','onion@740,760,1.7','big@540,1130:100|mg inulin'],'Ni pulak inulin, seratus miligram. Inulin tu, sejenis serat.'),
 P('w2','Sebiji sehari','Infinity Probiotics Plus','Tiga puluh kapsul, sebiji sehari. Tu la Infinity Probiotics Plus.',1),
 B('teal','w2','Dah faham?','Tekan beg kuning','[cheerful] Senang je kan? Dah faham, baru tekan beg kuning.','happy up'))
V(27,'parcel-sampai','w3',
 S('ruang',H,'Parcel sampai!','Jangan koyak lagi',['w3@280 happy up','parcel@770,900,1.7'],'[excited] Parcel sampai! Eh kejap, kejap, jangan koyak lagi!'),
 S('ruang','TIP','Rakam dulu','Masa buka kotak',['w3@280 ok r','rakam@770,860,1.8'],'Rakam masa buka. Kalau barang rosak, senang nak claim.'),
 P('w3','Kotak putih, botol kaca','Infinity Probiotics Plus','Haa, ni dia. Infinity Probiotics Plus. Kotak putih, botol kaca.',3),
 S('teal','SEMAK','Cek 3 benda','Sebelum makan',['list@0,640:Seal elok|Tarikh luput|Scan hologram'],'Cek seal dia, tarikh luput, lepas tu scan hologram.'),
 B('kuning','w3','Nak parcel jugak?','Tekan beg kuning','[laughs] Nak rasa dapat parcel jugak? Tekan beg kuning tu.','happy wave'))
V(29,'mahal-la','w1',
 S('kedai',H,'"Mahal la!"','Dah banding ke belum?',['w1@280 mad hip','coin@770,860,1.6'],'Mahal la! [chuckles] Eh kejap, dah banding ke belum?'),
 S('biru','BANDING','Bukan harga botol','Tengok berapa hari',['list@0,640:#Berapa kapsul?|#Berapa sehari?|#Tahan berapa hari?'],'Jangan banding harga botol. Tengok berapa kapsul, tahan berapa hari.'),
 P('w1','30 kapsul, 30 hari','Infinity Probiotics Plus','Infinity Probiotics Plus, tiga puluh kapsul, untuk tiga puluh hari.',1),
 S('coral','BANDING','Tengok isi dia','6 bakteria baik + inulin',['bugs@1','bottle@540,1410,.55'],'Lepas tu tengok isi dia. Enam jenis bakteria baik, dengan inulin.'),
 B('kuning','w1','Banding sekarang','Harga di beg kuning','[cheerful] Tekan beg kuning, tengok harga, lepas tu banding sendiri.'))
V(32,'laci-ofis','w3',
 S('ofis',H,'Pukul 4 petang','Tangan cari keropok',['w3@280 sad think','clock@770,820,1.6'],'[sighs] Pukul empat petang kat ofis. Tangan dah cari keropok.'),
 S('ofis',H,'Laci ofis aku','Keropok, coklat, biskut',['w3@280 wow r','laci@770,900,1.7'],'Buka laci. Keropok, coklat, biskut. Buah? [laughs] Takde.'),
 S('dapur','TIP','Tukar satu','Satu je dulu',['banana@300,820,2','glass@770,840,1.7'],'Tukar satu je dulu. Keropok tu, ganti dengan pisang.'),
 P('w3','Suplemen? Kapsul je','Infinity Probiotics Plus','Suplemen pulak, Infinity Probiotics Plus. Sebiji, lepas lunch.'),
 B('hijau','w3','Geng ofis','Tekan beg kuning','[cheerful] Geng ofis, tekan beg kuning. Boss tak nampak. [laughs]','happy wave'))
V(36,'tak-tahu-nak-mula','w1',
 S('taman',H,'Nak mula jaga diri','Tapi mana satu?',['w1@280 sad think','q@770,820,1.7'],'[sighs] Nak mula jaga diri, tapi... tak tahu nak start mana.'),
 S('taman','MULA','Satu-satu','Jangan borong semua',['list@0,640:#Minum air|#Tambah sayur|#Tidur cukup'],'Jangan buat semua sekali gus. Air dulu, sayur, lepas tu tidur.'),
 P('w1','Lepas tu, kalau nak','Infinity Probiotics Plus','Dah okay, nak tambah suplemen? Ni satu pilihan. Infinity Probiotics Plus.'),
 S('coral','PENTING','Ada makan ubat?','Tanya doktor dulu',['w1@280 ok think','steto@760,860,1.7'],'Kalau ada penyakit, ke tengah makan ubat, tanya doktor dulu tau.'),
 B('biru','w1','Simpan dulu pun boleh','Beg kuning kat bawah','Tak payah rushing. Tekan beg kuning, simpan dulu.'))
V(38,'musim-kenduri','w2',
 S('taman',H,'Musim kenduri','3 jemputan, 1 hari',['w2@270 happy hold','m1@810 happy hold','plate@540,1130,1.3'],'[laughs] Tiga kenduri dalam sehari. Rendang, nasi minyak, tambah lagi!'),
 S('taman',H,'Acar pun tertinggal','Yang hijau takde',['w2@280 wow shrug','veg@770,900,1.6'],'Balik rumah baru sedar, acar dengan ulam langsung tak sentuh.'),
 P('w2','Rutin tetap jalan','Infinity Probiotics Plus','Kenduri kenduri jugak, rutin jangan hilang. Ni Infinity Probiotics Plus.'),
 S('dapur','CARA MAKAN','Sebiji sehari','Kenduri 3 pun, sebiji je',['w2@280 happy r','plate@760,900,1.4','caps@760,640,1.2'],'Sebiji sehari, lepas makan. Kenduri tiga pun, tetap sebiji je tau!'),
 B('coral','w2','Tag geng kenduri','Tekan beg kuning','[cheerful] Tag geng kenduri korang. Link ada kat beg kuning.','happy wave'))
V(40,'azam-tahun-baru','w3',
 S('ungu','AZAM','Azam tahun lepas','Siapa dah lupa?',['w3@280 wow think','cal@770,860,1.9'],'[laughs] Azam tahun lepas, nak jaga makan. Siapa dah lupa?'),
 S('kuning','AZAM','10 azam? Satu je','Tapi hari-hari',['vs@0:cal|10 azam|tick|1 je'],'Tahun ni jangan buat sepuluh. Buat satu je, tapi hari-hari.'),
 S('taman','PILIH SATU','Yang kecil je','Mudah nak kekal',['list@0,640:Sayur setiap hari|Air kosong cukup|Rutin suplemen'],'Sayur hari-hari ke, air kosong ke, suplemen ke. Pilih satu.'),
 P('w3','Kalau pilih suplemen','Infinity Probiotics Plus','Kalau pilih suplemen, Infinity Probiotics Plus. Tiga puluh kapsul, sebulan.',1),
 B('hijau','w3','Mula sekarang','Tekan beg kuning','[cheerful] Komen azam korang apa. Lepas tu, tekan beg kuning.','happy up'))
V(41,'3-benda-kena-tahu','w1',
 S('ungu','SENARAI','3 benda','Nombor 3 paling penting',['w1@280 happy r','big@770,860:3|benda'],'Tiga benda kena tahu pasal produk ni. Nombor tiga tu, paling penting.'),
 S('teal','NOMBOR 1','Kapsul je','Tak payah bancuh',['vs@0:serbuk|Bancuh|caps|Telan'],'Satu. Dia kapsul. Takde bancuh-bancuh, takde shaker.'),
 P('w1','6 jenis bakteria baik','Nombor 2','Dua. Infinity Probiotics Plus ni, ada enam jenis bakteria baik.',2),
 S('ruang','NOMBOR 3','Ada nombor MAL','Semak di laman NPRA',['w1@280 happy r','cari@770,860,1.8'],'Tiga. Nombor MAL ada kat kotak, korang boleh semak sendiri.'),
 B('kuning','w1','Tahu dah?','Tekan beg kuning','[cheerful] Dah tahu, kan? Tekan beg kuning, tengok harga.'))
V(43,'pov-kapsul','w2',
 S('teal','POV','Tolong! Aku kapsul','3 bulan dalam laci',['caps@540,860,3','say@540,640:Tolong!'],'[crying] Tolong! Aku kapsul. Dah tiga bulan duduk dalam laci ni!'),
 S('bilik','POV','Tuan aku hilang','Makan 2 hari je',['laci@540,900,2'],'[sighs] Tuan aku beli, makan dua hari, lepas tu... hilang.'),
 S('biru','POV','30 beradik','Semua menunggu',['grid'],'Adik-beradik aku tiga puluh orang tau. Semua tunggu giliran!'),
 S('dapur','POV','Letak tepi pinggan','Infinity Probiotics Plus',['bottle@330,1420,1.2','plate@770,1000,1.3'],'Keluarkan la kami. Infinity Probiotics Plus, letak tepi pinggan.'),
 B('kuning','w2','Janji jaga aku?','Tekan beg kuning','[laughs] Janji nak jaga kami? Haa, tekan beg kuning.','happy wave'))
V(44,'sedia-ramadan','w3',
 S('malam','RAMADAN','Sebelum Ramadan','Rutin dah plan?',['w3@280 ok think','cal@770,860,1.9'],'Ramadan nak dekat dah. Rutin makan korang, dah plan ke belum?'),
 S('malam','SOALAN','Suplemen bila?','Pilih satu waktu',['list@0,680:#Lepas berbuka|#Lepas sahur'],'Suplemen macam mana? Lepas berbuka boleh, lepas sahur pun boleh.'),
 P('w3','30 kapsul','Infinity Probiotics Plus','Infinity Probiotics Plus ni tiga puluh kapsul, sebiji je sehari.',1),
 S('kuning','KIRA','Cukup sebulan','Ngam satu Ramadan',['grid'],'So sebotol tu, ngam-ngam untuk sebulan Ramadan.'),
 B('ungu','w3','Sedia awal','Tekan beg kuning','[cheerful] Nak sedia awal? Tekan beg kuning kat bawah ni.'))
V(46,'troli-penuh','w1',
 S('bilik',H,'Troli penuh','Gaji belum masuk',['w1@280 sad hold','hp@770,860,1.8'],'[sighs] Troli penuh... gaji belum masuk. Siapa relate?'),
 S('biru','TIP','Susun ikut penting','Bil dulu tau',['list@0,640:#Bil dan sewa|#Barang dapur|#Baru yang lain'],'Susun dulu. Bil, barang dapur, lepas tu baru yang lain.'),
 P('w1','Yang ni kira sebulan','Infinity Probiotics Plus','Yang ni pulak, bajet dia bulanan. Infinity Probiotics Plus, sebotol sebulan.',3),
 S('hijau','TIP','Simpan dalam troli','Gaji masuk, decide',['w1@280 happy r','cal@770,860,1.8'],'Simpan je dulu dalam troli. Gaji masuk nanti, baru decide.'),
 B('coral','w1','Simpan dalam troli','Tekan beg kuning','[cheerful] Tekan beg kuning, simpan dalam troli. Beli bila dah ready!','happy up'))
V(48,'20-saat','w2',
 S('kuning','LAJU','20 saat je','Semua kena tahu',['w2@280 happy up','clock@770,840,1.8'],'[excited] Dua puluh saat! Semua pasal produk ni. Sedia? Go!'),
 P('w2','30 kapsul','Infinity Probiotics Plus','Infinity Probiotics Plus. Suplemen makanan. Tiga puluh kapsul sebotol.',1),
 S('coral','LAJU','6 bakteria baik','Campur inulin',['bugs@1','bottle@540,1410,.55'],'Dalam dia, enam jenis bakteria baik, campur inulin.'),
 S('dapur','LAJU','Sebiji sehari','Dewasa, lepas makan',['w2@270 happy r','plate@760,900,1.4','caps@760,640,1.2'],'Orang dewasa, sebiji sehari, lepas makan.'),
 B('teal','w2','Harga? Kat sini','Tekan beg kuning','[laughs] Penat! Harga, korang tekan beg kuning sendiri.','happy wave'))
V(49,'5-soalan','w1',
 S('ungu','SOAL JAWAB','5 soalan laju','Tanpa pusing-pusing',['w1@280 happy up','big@770,860:5|soalan'],'[cheerful] Lima soalan, lima jawapan. Takde pusing-pusing!'),
 P('w1','Nama? Bentuk?','Infinity Probiotics Plus','Nama? Infinity Probiotics Plus. Bentuk? Kapsul.',3),
 S('kuning','SOAL JAWAB','Berapa biji?','30 sebotol',['grid'],'Berapa biji? Tiga puluh. Tahan berapa lama? Sebulan.'),
 S('coral','SOAL JAWAB','Ini ubat ke?','Bukan, suplemen',['vs@0:steto|Bukan ubat|caps|Suplemen'],'Ubat ke? Bukan. Ni suplemen makanan je tau.'),
 B('biru','w1','Soalan ke-6?','Komen kat bawah','Ada soalan keenam? Komen. Nak harga? Tekan beg kuning.','happy wave'))
V(50,'red-flag-sayur','w2',
 S('malam',H,'Red flag ke ni?','Dia asingkan sayur',['w2@270 mad think','m2@810 happy hold','veg@540,1130,1.1','say@270:Hmm...'],'[gasps] First date, dia asingkan semua sayur. Red flag ke ni?'),
 S('malam',H,'Green flag','Dia habiskan sayur kau',['w2@270 happy hold','m2@810 happy up','say@800:Bagi aku!'],'[laughs] Green flag? Dia habiskan sayur kau sekali!'),
 P('w2','Ada bakteria baik','Infinity Probiotics Plus','Bercakap pasal ni, Infinity Probiotics Plus. Bakteria baik, dengan inulin.',4),
 S('dapur','INGAT','Sayur tetap kena','Suplemen tambahan je',['w2@280 happy r','veg@760,880,1.6'],'Tapi sayur tetap kena makan. Yang ni tambahan je, okay?'),
 B('coral','w2','Tag dia','Tekan beg kuning','[cheerful] Tag si dia yang kutip sayur tu. Beg kuning kat bawah!','happy wave'))
assert len(N)==29,len(N)
