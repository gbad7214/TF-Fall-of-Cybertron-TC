import json
units=[json.loads(l) for l in open('loc/units.jsonl',encoding='utf-8')]
sb=[u for u in units if u['file']=='Switchboard.int']
for sec in ['WL_DX_SWRM01','WL_DX_SNPD01','WL_DX_SLDA01','WL_DX_SLDA02','WL_DX_LPRD01','WL_DX_GRD01','WL_DX_SHGD01','WL_DX_FLYA01','WL_DX_RKTA01','WL_DX_TTNA01','WL_DX_BUMBEE']:
    us=[u for u in sb if u['section']==sec]
    print('=== %s (%d) ===' % (sec,len(us)))
    for u in us[:6]:
        print(' ', u['source'][:110])
    print()
