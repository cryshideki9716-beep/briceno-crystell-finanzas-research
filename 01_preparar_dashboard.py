from pathlib import Path
import pandas as pd, json, hashlib
from plotly.offline import get_plotlyjs
root=Path(__file__).resolve().parent
base=root/'assets'/'data'
p=base/'panel_1081.csv'; d=pd.read_csv(p); m=pd.read_csv(base/'serie_mensual.csv')
assert len(d)==1081 and d.ISIN.nunique()==17 and d.mes.nunique()==72 and not d.duplicated(['mes','ISIN']).any()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='046f1afbcb5ec4323c2ab81b0d1bfeee256b22821f285a4c4fdcb8bbd1d3f19f'
assert len(m)==72 and m.mes.is_unique
cols=['mes','ISIN','emisor_documentado','Y_tir','X1_tasa_corporativa_largo_plazo','X2_plazo','X3_bono_soberano','X4_tasa_referencia']
assert not d[cols].isna().any().any()
obj={'panel':json.loads(d[cols].to_json(orient='records',double_precision=15)), 'mensual':json.loads(m.to_json(orient='records',double_precision=15)), 'modelos':json.loads(pd.read_csv(base/'modelos.csv').to_json(orient='records',double_precision=15)), 'coef':json.loads(pd.read_csv(base/'coeficientes.csv').to_json(orient='records',double_precision=15))}
(root/'dashboard-data.js').write_text('window.FIN_DATA='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';',encoding='utf-8')
(root/'plotly.min.js').write_text(get_plotlyjs(),encoding='utf-8')
print('OK: 1081 observaciones, 17 ISIN, 72 meses; originales intactos')
