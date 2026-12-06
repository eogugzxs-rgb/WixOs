from pathlib import Path
import ast, importlib.util, subprocess, xml.etree.ElementTree as ET
p=Path(__file__).parent
base=p/'config/includes.chroot'
module=base/'usr/local/lib/wixos/hardware.py'
spec=importlib.util.spec_from_file_location('hardware',module)
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
for code,battery,expected in [(3,False,'desktop'),(9,False,'laptop'),(10,True,'laptop'),('',True,'laptop'),('',False,'unknown')]:
 assert h.classify(code,battery)[0]==expected
info=h.gather();assert info['processor'] and info['kernel']; print('Hardware: OK (5 classificações e leitura local)')
for f in [module,base/'usr/local/bin/wixos-settings']:
 ast.parse(f.read_text());print('Python OK:',f.name)
for f in list(base.rglob('*.xml'))+list(base.rglob('*.svg')):ET.parse(f)
print('XML/SVG: OK')
for f in [p/'build.sh',base/'usr/local/bin/wixos-first-session',p/'config/hooks/live/0900-wixos.hook.chroot']:
 subprocess.run(['bash','-n',str(f)],check=True)
print('Shell: OK (sintaxe)')
print('Não testa dependências Debian, interface GTK, boot, nem a ISO.')
