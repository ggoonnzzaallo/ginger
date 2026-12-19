from pathlib import Path
import json
objects=json.loads(Path('objects.json').read_text())
assert len(objects)==19
Path('Alpine-C.html').write_text(Path('viewer.template.html').read_text().replace('__CAD_DATA__',json.dumps(objects,separators=(',',':'))))
