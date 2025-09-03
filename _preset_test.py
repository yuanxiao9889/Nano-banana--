import sys, os, json, time
sys.path.append(os.path.abspath('g:/'))
from Comfyui_BananaTutuapi.TutuPresetManager import TutuPresetManager

m = TutuPresetManager()

def pfx(label, obj):
    print(label, json.dumps(obj, ensure_ascii=False))

# 1) list before
lb = m.list_presets()
pfx('LIST_BEFORE', lb)

# 2) create
title = f"测试新增_{int(time.time())}"
cr = m.create_preset(title, '内容ABC')
pfx('CREATE', cr)

# 3) list after create
la = m.list_presets()
pfx('LIST_AFTER_CREATE', la)

# 4) update first item if exists
if la.get('data'):
    pid = la['data'][-1]['id']
    title_existing = la['data'][-1]['title']
    ur = m.update_preset(pid, title_existing, '内容DEF-已更新')
    pfx('UPDATE', ur)

    # 5) list after update
    lu = m.list_presets()
    pfx('LIST_AFTER_UPDATE', lu)

    # 6) delete the created one
    dr = m.delete_preset(pid)
    pfx('DELETE', dr)

    # 7) list after delete
    ld = m.list_presets()
    pfx('LIST_AFTER_DELETE', ld)