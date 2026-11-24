from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parents[1]
m=json.loads((root/"data/manifest.json").read_text())
for row in m["files"]:
 p=root/row["path"];assert p.stat().st_size==row["bytes"];assert hashlib.sha256(p.read_bytes()).hexdigest()==row["SHA256"]
print("PASS",len(m["files"]),"bundled-data checksums")
