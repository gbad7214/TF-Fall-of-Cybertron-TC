import json, collections
units=[json.loads(l) for l in open('loc/units.jsonl',encoding='utf-8')]
sb=[u for u in units if u['file']=='Switchboard.int']
def show(sec, n=12, skip=0):
    us=[u for u in sb if u['section']==sec]
    print('=== %s (%d) ===' % (sec,len(us)))
    for u in us[skip:skip+n]:
        print(u['id'], '|', u['key'], '|', u['source'])
for sec in ['WL_DX_SLDD01','WL_DX_SLDD02','WL_DX_TLTRN','WL_DX_JETFIR','WL_DX_STSCRM','WL_DX_ONSLT','WL_DX_GRMLOK','WL_DX_CLFJMP','WL_DX_OPRIME','WL_DX_RTCHET','WL_DX_SNPD01']:
    show(sec, 8)
    print()
