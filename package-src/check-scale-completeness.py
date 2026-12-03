"""Identify old commercial copy that must be rewritten before publishing Scale-only."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, re
ROOT=Path(__file__).resolve().parent.parent
sectors=json.loads((ROOT/'sector-pages-src/pages.json').read_text(encoding='utf-8'))
original=['salones-estetica']+['gestion-redes-sociales-'+x for x in ['gimnasios','restaurantes','clinicas-dentales','inmobiliarias','academias','comercios','abogados','fisioterapia','veterinarias']]
paths=['index.html']+[p+'/index.html' for p in original+['gestion-redes-sociales-'+d['slug'] for d in sectors]+['gestion-redes-sociales','precios-gestion-redes-sociales','gestion-redes-sociales-murcia']]
problems=[]
for page in paths:
 soup=BeautifulSoup((ROOT/page).read_text(encoding='utf-8'),'html.parser')
 text=' '.join(soup.stripped_strings)
 stale=bool(re.search(r'\b(?:Growth|Starter)\b|(?<!\d)(?:199|299)\s*€|30\s+(?:publicaciones|contenidos|al mes)',text,re.I))
 if stale: problems.append(page)
report={'total':len(paths),'pagesWithOldOffer':len(problems),'pending':problems}
(ROOT/'package-src/scale-readiness.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if problems:
 print(f'PENDIENTE: {len(problems)} de {len(paths)} páginas conservan referencias visibles de la oferta anterior.');raise SystemExit(1)
print(f'OK: {len(paths)} páginas sin oferta anterior visible.')
