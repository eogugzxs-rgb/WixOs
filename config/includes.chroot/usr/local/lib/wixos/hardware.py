"""Read hardware information without elevated permissions."""
from pathlib import Path
import platform, subprocess, shutil, json

def read(path):
    try: return Path(path).read_text(errors='replace').strip()
    except OSError: return ''

def command(*args):
    try: return subprocess.check_output(args, text=True, stderr=subprocess.DEVNULL, timeout=4).strip()
    except (OSError, subprocess.SubprocessError): return ''

def classify(chassis, batteries=False):
    try: code=int(chassis)
    except (TypeError,ValueError): code=0
    if code in {8,9,10,14,30,31,32}: return 'laptop','Notebook / Laptop'
    if code in {3,4,5,6,7,13,15,16,17,23,24,35,36}: return 'desktop','Computador / Desktop'
    if batteries: return 'laptop','Notebook / Laptop'
    return 'unknown','Tipo não identificado'

def gather():
    batteries=any(read(p/'type')=='Battery' and read(p/'scope')!='Device' for p in Path('/sys/class/power_supply').glob('*'))
    kind,label=classify(read('/sys/class/dmi/id/chassis_type'),batteries)
    cpu=next((x.split(':',1)[1].strip() for x in read('/proc/cpuinfo').splitlines() if x.startswith('model name') and ':' in x),platform.machine())
    memory=next((x for x in read('/proc/meminfo').splitlines() if x.startswith('MemTotal:')), '')
    try: ram=f'{int(memory.split()[1])/1024**2:.1f} GiB utilizáveis'
    except (IndexError,ValueError): ram='Não identificado'
    # Human-readable output from pciutils, including discrete and integrated GPUs.
    graphics=[x.split(': ',1)[-1] for x in command('lspci').splitlines() if any(k in x for k in ('VGA compatible controller','3D controller','Display controller'))]
    try:
        disks=json.loads(command('lsblk','-J','-d','-o','NAME,SIZE,TYPE,MODEL')).get('blockdevices',[])
        storage='\n'.join(f"{d.get('model') or d['name']} · {d['size']}" for d in disks if d.get('type')=='disk')
    except (ValueError,KeyError,TypeError): storage=''
    return {'kind':kind,'device':label,'model':' '.join(filter(None,[read('/sys/class/dmi/id/sys_vendor'),read('/sys/class/dmi/id/product_name')])) or 'Não identificado','processor':cpu,'memory':ram,'graphics':'\n'.join(graphics) or 'Não identificada','storage':storage or 'Não identificado','kernel':platform.release(),'architecture':platform.machine(),'version':read('/usr/share/wixos/version') or '1.0 Alpha (build 1000)'}

if __name__=='__main__': print(json.dumps(gather(),ensure_ascii=False,indent=2))
