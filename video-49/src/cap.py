# PLAN.md (strategy, posting order) and CAPTION.md (one caption per video) for the 50 videos
from scripts import R
D='/home/user/Claude/video-49/'
SAFE='Suplemen makanan, bukan ubat. Hamil, menyusu, ada penyakit atau makan ubat? Tanya doktor dulu.'
# number: (audience, pain or objection, angle, caption)
M={
1:('Suami isteri','Asyik lupa makan','Lawak rumah tangga','Siapa selalu kena tegur macam ni? 😂'),
2:('Pernah beli, tak habis','Rutin leceh','Mengaku je','Berapa botol tak habis kat rumah? Komen jujur 😂'),
3:('Keluarga','Tak faham produk','Lawak atuk','Atuk korang pun suka tanya macam ni? 😂'),
4:('Orang ofis','Lunch tanpa sayur','Mengaku je','Siapa selalu tolak sayur ke tepi? Mengaku 😂'),
5:('Kaki lepak','Makan lewat, takde sayur','Identiti','Geng mamak 12 malam, lapor diri ✋'),
6:('Orang sibuk pagi','Malas bancuh','Masalah lawan senang','Shaker semalam dah basuh belum? 😅'),
7:('Suami','Isteri makan last','Emosi','Para suami, isteri dah makan ke belum? 🤍'),
8:('Rasa mahal','Harga','Kira kos sehari','Kopi laju, suplemen fikir 3 malam 😂 Cuba kira.'),
9:('Baru nak beli','Tak tahu bila makan','Soal jawab','Sebelum ke lepas makan? Simpan video ni 📌'),
10:('Umum','Tak cukup sayur','Fakta mengejut','95.1% orang dewasa Malaysia tak cukup buah dan sayur (NHMS 2023). Korang termasuk tak?'),
11:('Skeptik','Tak percaya iklan','Jangan beli','Jangan beli ni kalau korang harap magik ❌'),
12:('Suka ilmu','Tak kenal inulin','Rasa ingin tahu','Inulin, bukan insulin tau! 😅'),
13:('Tak suka sayur','Kutip sayur','Identiti','Tag kawan yang kutip taugeh satu-satu 😂'),
14:('Orang sibuk pagi','Serbuk bergumpal','Masalah lawan senang','Penat goncang, tumpah pulak 😩'),
15:('Kali pertama','Takut membazir','Kurangkan risiko','Jangan terus borong. Satu dulu.'),
16:('Takut kena tipu','Barang tiruan','Cek sendiri','Jangan percaya aku. Cek sendiri 🔍'),
17:('Rasa mahal','Harga','Kira kos sehari','Mahal ke murah? Bahagi 30 dulu.'),
18:('Orang ofis','Asyik lupa','Cerita kawan','Nyaris dia minta sebiji 😂'),
19:('Orang sibuk pagi','Pagi kelam-kabut','Identiti','Alarm ke-5 baru bangun? Sama la kita 😅'),
20:('Ayah','Takde masa sendiri','Emosi','Anak dah tidur. Akhirnya, masa ayah pulak 🌙'),
21:('Anak muda','Makan ikut suka','Lawak atuk','Atuk dah tegur tu. Dengar cakap 😂'),
22:('Kaki shopping','Takut membazir','Tapis 3 soalan','Scroll 1 pagi, sedar-sedar 5 barang dalam troli 😂'),
23:('Kaki travel','Rutin hilang','Mudah dibawa','Balik kampung kali ni bawa apa? 🧳'),
24:('Suami isteri','Elak makan sayur','Lawak rumah tangga','Siapa pun buat macam ni? Tag isteri 😂'),
25:('Orang sibuk','Asyik lupa','Tip','Set reminder sekarang, sebelum lupa 📌'),
26:('Suka ilmu','Tak faham label','Ajar baca label','Simpan, buka balik masa beli suplemen 📌'),
27:('Kaki shopping','Barang rosak','Unboxing','Jangan koyak lagi! Rakam dulu 📦'),
28:('Dah beli','Ragu barang elok ke','Semak','Seal koyak? Jangan makan. Simpan 📌'),
29:('Rasa mahal','Harga','Jawab alasan','"Mahal la!" Dah banding ke belum?'),
30:('Orang gaji','Bajet','Identiti','Gaji masuk, gaji keluar. Siapa relate? 😭'),
31:('Suami isteri','Berebut barang','Lawak rumah tangga','Siapa makan kapsul aku?! 😤'),
32:('Orang ofis','Ngemil pukul 4','Mengaku je','Tunjuk laci ofis korang 😂'),
33:('Keluarga','Dulu lawan sekarang','Lawak atuk','Atuk korang pun geng ulam? 🌿'),
34:('Gym','Protein je, takde serat','Identiti','Gym bro, sayur bila? 😂 Tag dia.'),
35:('Pelajar','Mi segera hujung bulan','Identiti','Hujung bulan kat hostel, menu apa? 😭'),
36:('Baru nak mula','Tak tahu nak mula mana','Langkah kecil','Tak payah buat semua. Satu dulu 🌱'),
37:('Kerja atas jalan','Makan tak tentu masa','Identiti','Geng atas jalan, lapor diri 🚗'),
38:('Kaki makan','Makan lebih masa kenduri','Identiti','Berapa kenduri minggu ni? 😂'),
39:('Kaki makan','Buffet','Lawak','Buffet mesti balik modal kan? 😂'),
40:('Azam tahun baru','Azam tak kekal','Bermusim','Azam korang tahun ni apa? Komen 👇'),
41:('Umum','Tak kenal produk','Senarai','Nombor 3 paling penting. Tengok sampai habis.'),
42:('Suka ilmu','Salah faham','Kuiz','Betul ke salah? Jawab sebelum tengok 👇'),
43:('Pernah beli, tak habis','Suplemen terbiar','POV','Kesian dia, 3 bulan dalam laci 😭'),
44:('Bersedia Ramadan','Rutin puasa','Bermusim','Ramadan nak dekat. Rutin dah plan? 🌙'),
45:('Baru nak mula','Tak kekal','Cabaran','30 hari. Satu tabiat. Berani? 💪'),
46:('Kaki shopping','Gaji belum masuk','Simpan dalam troli','Troli penuh, gaji belum masuk 😭 Siapa sama?'),
47:('Skeptik','Tak percaya iklan','Jawab alasan','Tag abang korang yang semua benda tak percaya 😂'),
48:('Umum','Nak cepat','Laju','20 saat, semua ada. Go! ⏱️'),
49:('Umum','Banyak soalan','Soal jawab','Ada soalan keenam? Komen 👇'),
50:('Anak muda','Tak suka sayur','Lawak dating','Red flag ke green flag? 👇'),
}
assert len(M)==len(R)==50
W=[[2,29,11,31,8,16,43],[10,24,7,14,46,40,48],[21,5,41,17,22,1,26],[50,13,47,20,6,49,30],[32,18,27,15,3,34,23],[36,4,42,45,12,35,38],[44,33,9,37,19,25,28,39]]
assert sorted(sum(W,[]))==list(range(1,51))
NM=['Uji 7 pain point','Kembangkan, dan azam tahun baru','Lawak dan harga','Identiti dan kongsi','Ofis dan keluarga','Mula dan tip','Ramadan dan baki']
f=lambda i:f'{i:02d}-{R[i-1][0]}'
with open(D+'CAPTION.md','w') as o:
    o.write('# Caption 50 video\n\nSalin perenggan di bawah setiap nombor. Susunan post ada dalam `PLAN.md`.\n')
    for i in range(1,51): o.write(f"\n## {f(i)}\n\n{M[i][3]}\n\nDetail dan harga kat beg kuning 👇 {SAFE}\n\n#infinityprobioticsplus #tiktokshopmalaysia #racuntiktok\n")
with open(D+'PLAN.md','w') as o:
    o.write('''# Plan jualan 50 video: Infinity Probiotics Plus

## Kenapa orang tak beli, dan video yang jawab

| Halangan | Jawapan dalam video | Video |
|---|---|---|
| Mahal | Bahagi 30 hari, banding dengan kopi | 8, 17, 29 |
| Takut tertipu | Cek MAL, kedai dan hologram sendiri | 16, 11, 47 |
| Pernah beli, tak habis | Sebiji sehari, sebotol sebulan | 2, 43, 22 |
| Leceh | Kapsul, tak payah bancuh | 14, 6, 41 |
| Belum ada duit | Simpan dalam troli dulu | 46, 30, 36 |

## Cara post

- Satu video sehari ikut susunan di bawah. Naik ke 2 atau 3 sehari kalau view tak jatuh.
- Setiap video: tag produk, hidupkan pendedahan kandungan komersial, hidupkan label AI.
- Pin satu komen: "Harga hari ni kat beg kuning. Ada soalan? Tanya sini."
- Balas setiap soalan dalam komen. Soalan yang kerap berulang jadi video seterusnya.

## Komen untuk dipin pada video 8, 17 dan 29

> Kira-kira RM2.20 sehari je kalau harga RM66 sebotol. Harga boleh berubah, tengok yang terkini kat beg kuning.

## Cara baca keputusan

Banding antara video sendiri.

| Apa jadi | Maksudnya | Tindakan |
|---|---|---|
| Ramai lari dalam 3 saat pertama | Hook lemah | Tukar ayat pertama, kekalkan yang lain |
| Tengok habis, tapi tak klik produk | Ajakan lemah | Guna ajakan daripada video yang dapat klik |
| Klik, tapi tak beli | Harga, review atau halaman produk | Tunggu promosi atau semak halaman kedai, bukan tukar video |
| Klik dan beli | Pemenang | Buat 5 versi: hook baru, isi sama |

Selepas 7 video pertama, pilih 2 angle dengan **klik produk dan jualan** paling tinggi. Jangan pilih ikut view sahaja.

''')
    for k,(n,w) in enumerate(zip(NM,W),1):
        o.write(f'## Set {k}: {n}\n\n| Video | Audience | Pain point | Angle |\n|---|---|---|---|\n'+''.join(f'| `{f(i)}` | {M[i][0]} | {M[i][1]} | {M[i][2]} |\n' for i in w)+'\n')
    o.write('Pengecualian ikut tarikh: post video 40 antara 28 Disember dan minggu pertama Januari. Post video 44 dari pertengahan Januari sampai Ramadan (dijangka 8 Februari 2027).\n')
