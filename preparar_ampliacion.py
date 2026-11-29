import csv,json,statistics,math
from pathlib import Path
p=Path(__file__).parent
with (p/'assets/data/serie_mensual.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
keys=['d_Y_tir','d_X1_tasa_corporativa_largo_plazo','d_X2_plazo','d_X3_bono_soberano','d_X4_tasa_referencia']
r=[x for x in rows if all(x[k] for k in keys)]; a=[[float(x[k]) for x in r] for k in keys]
with (p/'assets/data/panel_1081.csv').open(encoding='utf-8-sig') as f: panel=list(csv.DictReader(f))
info={}
for x in panel:
 k=x['ISIN']; info.setdefault(k,{'emisor':x['emisor_documentado'],'fuentes':[]}); u=x['fuente_documental_url'];
 if u and u not in info[k]['fuentes']: info[k]['fuentes'].append(u)
(p/'ampliacion-data.js').write_text('window.EXTRA_ANALYSIS='+json.dumps({'corr':[[statistics.correlation(x,y) for y in a] for x in a],'n':len(r),'info':info},ensure_ascii=False)+';',encoding='utf-8')
