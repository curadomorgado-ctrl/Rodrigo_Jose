# Converte todos os .eps da pasta Downloads em .jpg (mesmo nome, mesma pasta).
# Precisa de: pip install pillow   +   Ghostscript instalado (https://ghostscript.com/releases/gsdnld.html)
import glob
from pathlib import Path
from PIL import Image, EpsImagePlugin

gs = glob.glob(
    r"C:\Program Files\gs\gs*\bin\gswin64c.exe"
)  # o Pillow usa o Ghostscript para ler EPS
if gs:
    EpsImagePlugin.gs_windows_binary = EpsImagePlugin.gs_binary = gs[-1]

pasta = Path.home() / "Downloads"
for f in pasta.glob("*.eps"):
    im = Image.open(f)
    im.load(scale=4)  # ~300 dpi
    im.convert("RGB").save(f.with_suffix(".jpg"), quality=95)
    print("feito:", f.with_suffix(".jpg").name)
