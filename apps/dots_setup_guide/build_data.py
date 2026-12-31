"""Rebuild the browser's local catalog from the shared data file."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
data=json.loads((root/'data.json').read_text(encoding='utf-8'))
(root/'data.js').write_text('globalThis.GUIDE_DATA = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
