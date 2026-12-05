"""Build the offline Windows player ZIP from compiled JARs and provisioned dependencies."""
import argparse
from pathlib import Path
import tempfile
import zipfile

root = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--runtime", type=Path, required=True)
parser.add_argument("--katago", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
files = {}

def include(source, target):
    if not source.is_file():
        raise FileNotFoundError(source)
    files[target] = source

def tree(source, target):
    for item in source.rglob("*"):
        if item.is_file():
            include(item, target + "/" + item.relative_to(source).as_posix())

for side in ("client", "server"):
    include(root / f"dist/qijian-{side}.jar", f"dist/qijian-{side}.jar")
for name in ("start-local.ps1", "stop-local.ps1", "scripts/runtime.ps1",
             "config/server.properties", "katago/gtp.cfg", "katago/ENGINE-LICENSE.txt",
             "katago/NETWORK-LICENSE.html"):
    include(root / name, name)
include(root / "启动本机两端测试.bat", "开始游戏.bat")
include(root / "停止本机测试服务.bat", "关闭本机服务.bat")
for exe in ("java.exe", "javaw.exe"):
    include(args.runtime / "bin" / exe, "runtime/bin/" + exe)
tree(args.runtime, "runtime")
include(args.katago / "engine/katago.exe", "katago/engine/katago.exe")
tree(args.katago / "engine", "katago/engine")
for model in ("b18c384nbt-humanv0", "kata1-b18c384nbt-s9996604416-d4316597426",
              "kata1-b28c512nbt-s13255194368-d5935380940", "kata1-zhizi-b40c768nbt-s11472M-d5982M"):
    name = model + ".bin.gz"
    include(args.katago / "models" / name, "katago/models/" + name)

args.output.parent.mkdir(parents=True, exist_ok=True)
with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False) as tmp:
    temporary = Path(tmp.name)
try:
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        for target, source in sorted(files.items()):
            archive.write(source, "QijianGo/" + target,
                          compress_type=zipfile.ZIP_STORED if target.endswith(".gz") else zipfile.ZIP_DEFLATED)
    temporary.replace(args.output)
finally:
    temporary.unlink(missing_ok=True)
