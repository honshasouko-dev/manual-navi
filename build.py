from pathlib import Path
from urllib.parse import quote
import json
root=Path(__file__).parent
files=sorted((root/'manuals').glob('*.pdf'))
items=[{'name':p.stem,'path':'manuals/'+quote(p.name)} for p in files]
(root/'manuals.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
