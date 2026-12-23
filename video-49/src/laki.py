# Every video is led by a man (voice "suara 1"). Turns the woman-led sales scripts into man-led ones; companions swap so couples stay couples.
import re
MAP={'w1':'m3','w2':'m1','w3':'m4','nek':'atuk'}
SLUG={7:'isteri-makan-last',20:'me-time-ayah',21:'atuk-tegur',24:'pilih-telur',3:'atuk-tanya'}
# (video, scene): new spoken line
SAY={(7,0):'[sighs] Isteri aku, semua orang dia suap dulu. Dia? Makan berdiri je.',(7,1):'Semua orang dia ingat. Diri sendiri jugak yang selalu last.',
(7,2):'Kalau nak bagi dia satu rutin senang, ni ha. Infinity Probiotics Plus.',(7,3):'Sebiji sehari, lepas makan. Tapi kalau isteri hamil, ke menyusu, tanya doktor dulu.',(7,4):'[chuckles] Para suami, peka la sikit. Tekan beg kuning kat bawah ni.',
(20,0):'[whispers] Anak dah tidur... [sighs] Akhirnya. Masa ayah pulak!',(20,3):'Lepas makan malam, sebiji. Siap, boleh sambung tengok bola. [chuckles]',
(24,0):'[laughs] Isteri masak sayur, aku ambil telur. Dia tanya, aku kata dah kenyang!',(24,1):'[chuckles] Rupanya dia potong halus, campur dalam telur tu. Kantoi aku!',(24,4):'[cheerful] Tag isteri korang. Lepas tu, tekan beg kuning.',
(1,0):'[chuckles] Isteri tanya, abang, dah makan suplemen? [sighs] Alamak, lupa lagi la!',
(3,0):'[curious] Atuk aku tanya... cu, benda dalam botol ni apa, cu?',(3,1):'[laughs] Suplemen la, tuk. Bukan gula-gula tau!'}
TIT={(7,0):('Isteri makan last',None),(7,1):('Semua orang dijaga','Dia sendiri?'),(7,2):('Satu rutin untuk dia',None),(7,4):('Para suami, sini','Tekan beg kuning'),(20,4):('Ayah-ayah, tengok ni',None),(24,0):('Aku pilih telur',None),(3,0):('Atuk tanya:',None),(3,1):('Suplemen, tuk',None),(21,0):('Atuk nak tegur',None),(21,3):(None,None),(21,4):('Atuk pun reti',None)}
KEEP={(1,0),(24,0),(24,1),(7,0)}   # the wife stays on screen in these scenes
LEAD1={1:'m1',24:'m1'}
def laki(i,slug,k,sc):
    L=LEAD1.get(i,MAP.get(k,k))
    if k[0] not in 'wn': return slug,k,sc
    out=[]
    for j,s in enumerate(sc):
        s=dict(s);v=list(s['v'])
        if (i,j) not in KEEP:
            pair=any(re.match(r'm\d@',q) for q in v) and k!='nek'
            def f(q):
                m=re.match(r'(w\d|nek|m\d)@',q)
                if not m: return q
                c=m[1];n=L if c==k else (k if c[0]=='m' and pair else c if c[0]=='m' else 'm1' if L!='m1' else 'm2')
                return n+q[len(c):]
            v=[f(q) for q in v]
        s['v']=v;s['say']=SAY.get((i,j),s['say'])
        t=TIT.get((i,j));s['t']=t[0] if t and t[0] else s['t'];s['s']=t[1] if t and t[1] else s['s']
        if i in(3,21):
            for q in('say','t','s','g'): s[q]=s[q].replace('Nenek','Atuk').replace('nenek','atuk').replace('NENEK','ATUK')
            s['v']=[q.replace(', nek',', tuk') for q in s['v']]
        out.append(s)
    return SLUG.get(i,slug),L,out
