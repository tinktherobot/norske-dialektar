import json
fy=json.load(open('no_simple.json'))
# group fylker into main dialect regions (approx, for background tint)
reg={'Finnmark':'nord','Troms':'nord','Nordland':'nord',
     'Nord-Trøndelag':'trøndelag','Sør-Trøndelag':'trøndelag',
     'Møre og Romsdal':'vest','Sogn og Fjordane':'vest','Hordaland':'vest','Rogaland':'vest',
     'Aust-Agder':'sør','Vest-Agder':'sør',
     'Akershus':'aust','Oslo':'aust','Østfold':'aust','Hedmark':'aust','Oppland':'aust',
     'Buskerud':'aust','Vestfold':'aust','Telemark':'aust'}
def flat(ring):
    xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
    return xs,ys
polys=[]
for f in fy['features']:
    n=f['properties']['name']
    for poly in f['geometry']['coordinates']:
        xs,ys=flat(poly[0])
        polys.append({'fylke':n,'region':reg[n],'x':xs,'y':ys})

places=[
 # ---- the big ones ----
 dict(n='Oslo',lat=59.913,lon=10.752,grp='aust',lvl='big',omr='Austnorsk (vikamål)',
   w=dict(jeg='jeg',ikke='ikke',hva='hva / åssen',hvordan='åssen',na='nå'),
   f="e-endingar i infinitiv («å kaste»), tjukk l, trykk på første staving i lånord"),
 dict(n='Bergen',lat=60.391,lon=5.322,grp='vest',lvl='big',omr='Vestnorsk (bergensk)',
   w=dict(jeg='eg',ikke='ikkje',hva='ka / kva',hvordan='koss',na='nå'),
   f="skarre-r, «eg», «ikkje», og samantrekt «e’kje / ha’kje»"),
 dict(n='Trondheim',lat=63.430,lon=10.395,grp='trond',lvl='big',omr='Trøndersk',
   w=dict(jeg='æ',ikke='itj',hva='ka',hvordan='korsn',na='no'),
   f="apokope («å kast», ikkje «å kaste»), jamvekt («å kastå» i inntrøndersk), «itj»"),
 dict(n='Tromsø',lat=69.649,lon=18.956,grp='nord',lvl='big',omr='Nordnorsk',
   w=dict(jeg='æ',ikke='itj / ikke',hva='ka / ke',hvordan='korleis / korsn',na='no'),
   f="pronomen føre namn («han Per, ho Kari»), manglande inversjon: «Ka du trur?»"),
 dict(n='Stavanger',lat=58.970,lon=5.733,grp='vest',lvl='big',omr='Sørvestlandsk (jærmål)',
   w=dict(jeg='eg',ikke='ikkje',hva='kva / ka',hvordan='koss',na='no'),
   f="skarre-r, «eg», «kva», sterke hokjønnsord"),
 dict(n='Kristiansand',lat=58.146,lon=7.995,grp='sør',lvl='big',omr='Sørlandsk (agdersk)',
   w=dict(jeg='jeg / eg',ikke='ikke / ikkje',hva='ka / kva',hvordan='koss',na='nå'),
   f="blandingsmål: austnorsk i aust, vestnorsk drag i vest, ofte «koss»"),
 # ---- the local ones ----
 dict(n='Vadsø',lat=70.074,lon=29.749,grp='nord',lvl='local',omr='Aust-finnmark',
   w=dict(jeg='æ',ikke='itj',hva='ka',hvordan='korleis',na='no'),
   f="innflyttarmål: finsk, kvensk og nordnorsk i lag; bymålet er e-mål, medan nabobygdene Ekkerøy og Kiby har vestnorske drag"),
 dict(n='Voss',lat=60.629,lon=6.416,grp='vest',lvl='local',omr='Vossamål (harding)',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='koss',na='no'),
   f="«eg» og «ikkje», medan nabodalane aust i Hardanger møter austnorske drag langs fjellkanten"),
 dict(n='Sogndal',lat=61.229,lon=7.100,grp='vest',lvl='local',omr='Indre sognemål',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='korleis',na='no'),
   f="a-ending i infinitiv: «å kasta», «ei veka» – medan Ytre Sogn rett vestover har e-mål («å fare»)"),
 dict(n='Florø',lat=61.599,lon=5.033,grp='vest',lvl='local',omr='Ytre sognemål / Sunnfjord',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='korleis',na='no'),
   f="e-mål: «å skrive», «ei veke» – berre eit fjell over har Sogndal a-endingar"),
 dict(n='Ålesund',lat=62.472,lon=6.155,grp='vest',lvl='local',omr='Sunnmørsmål',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='korleis',na='no'),
   f="«eg/ikkje/kva», palatalisering («hend»), men «jeg/ikke» i byen og «æ» i nokre bygder"),
 dict(n='Molde',lat=62.737,lon=7.160,grp='trond',lvl='local',omr='Romsdalsmål',
   w=dict(jeg='æ',ikke='itj / ikkje',hva='ka / kå',hvordan='korsn',na='no'),
   f="søre Sunnmøre i vest, trønderske drag i aust – Romsdal er sjølve blandingslandet"),
 dict(n='Røros',lat=62.574,lon=11.384,grp='trond',lvl='local',omr='Inntrøndersk (bergstad)',
   w=dict(jeg='æ',ikke='itj',hva='ka',hvordan='korsn',na='no'),
   f="jamvektsformer med å-å: «å kastå» – grep alt sør i Sør-Trøndelag"),
 dict(n='Oppdal',lat=62.594,lon=9.694,grp='trond',lvl='local',omr='Inntrøndersk',
   w=dict(jeg='æ',ikke='itj',hva='ka',hvordan='korsn',na='no'),
   f="inntrøndersk, men omringa av fjell – Dovrefjell skil det frå austlandet"),
 dict(n='Vågå',lat=61.875,lon=9.096,grp='aust',lvl='local',omr='Gudbrandsdalsmål (nord-austnorsk)',
   w=dict(jeg='æ / e',ikke='itte',hva='kva / ka',hvordan='åssen',na='nå'),
   f="kløyvd infinitiv etter jamvektslova: «å kasta» men «å skrive» – og «æ» for jeg"),
 dict(n='Trysil',lat=61.307,lon=12.243,grp='aust',lvl='local',omr='Østerdalsmål',
   w=dict(jeg='æ',ikke='inte / itte',hva='kva',hvordan='åssen',na='nå'),
   f="jamvekt gjev kløyvd infinitiv, og «æ» for jeg – grannekommunen Engerdal byter til «jeg»"),
 dict(n='Vinje',lat=59.626,lon=8.132,grp='aust',lvl='local',omr='Vest-Telemark (e-mål)',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='koss',na='no'),
   f="e-mål midt i austlandet: «eg», «ikkje», «kva» – språkøya i Telemark"),
 dict(n='Valle',lat=59.208,lon=7.525,grp='sør',lvl='local',omr='Setesdalsmål',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='koss',na='no'),
   f="konservativt mål: dativ lever («å Guni»), «vera», «dei» – skrive i lag med Ivar Aasen"),
 dict(n='Hardanger (Ulvik)',lat=60.567,lon=6.931,grp='vest',lvl='local',omr='Hardangermål',
   w=dict(jeg='eg',ikke='ikkje',hva='kva',hvordan='koss',na='no'),
   f="e-mål i infinitiv («å koma»), tjukk l i «hovud» → «hovu», rulle-r aust, skarre-r vest"),
]
data={'polys':polys,'places':places}
open('data.json','w').write(json.dumps(data,ensure_ascii=False))
print(len(polys),len(places))
