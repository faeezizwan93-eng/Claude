# caption + hashtags + posting order for the 49 videos
from scripts import R
END='Suplemen makanan, bukan ubat. Ada penyakit, mengandung atau makan ubat? Tanya doktor dulu.'
TAG='#infinityprobioticsplus #tiktokshopmalaysia #suplemen'
import re
with open('/home/user/Claude/video-49/CAPTION.md','w') as f:
    f.write('# Caption 49 video Infinity Probiotics Plus\n\nPost 1 hingga 3 video sehari, ikut nombor. Setiap kali: tag produk, hidupkan pendedahan komersial, hidupkan label AI.\n')
    asks=['Korang pun sama? 😂','Tag kawan yang macam ni 👇','Setuju tak?','Simpan dulu, nanti lupa 📌','Komen pengalaman korang 👇','Siapa baru tahu? 🙋']
    for i,(slug,sc) in enumerate(R,1):
        h=re.sub(r'\[.*?\] ?','',sc[0]['say'])
        f.write(f"\n## {i:02d}. {sc[0]['t']}\nFail: `{i:02d}-{slug}.mp4`\n\n> {h} {asks[i%6]}\n>\n> Detail dan harga kat beg kuning 👇 {END}\n> {TAG}\n")
