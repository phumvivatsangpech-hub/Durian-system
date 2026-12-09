import re,sys
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from summ import *
REC={'thiamethoxam':r'25\s?%.{0,8}WG','imidacloprid':r'(70\s?%.{0,8}WG|10\s?%.{0,8}SL)','dinotefuran':r'10\s?%.{0,8}WP','clothianidin':r'16\s?%.{0,8}SG','acetamiprid':r'20\s?%.{0,8}SP','lambda_cyhalothrin':r'(2\.5|5)\s?%.{0,8}(EC|CS)','deltamethrin':r'\b3\s?%.{0,8}EC','beta_cyfluthrin':r'2\.5\s?%.{0,8}EC','carbaryl':r'85\s?%.{0,8}(WP|SP)','diazinon':r'60\s?%.{0,8}EC','malathion':r'83\s?%.{0,8}EC','fipronil':r'\b5\s?%.{0,8}SC','flonicamid':r'50\s?%.{0,8}WG','buprofezin':r'25\s?%.{0,8}WP','pymetrozine':r'50\s?%.{0,8}WG','petroleum_oil':r'.','propargite':r'30\s?%.{0,8}WP','amitraz':r'20\s?%.{0,8}EC','hexythiazox':r'(1\.8|2)\s?%.{0,8}EC','metalaxyl':r'(25\s?%.{0,8}WP|35\s?%.{0,8}DS|\b5\s?%.{0,6}G)','fosetyl_aluminium':r'80\s?%.{0,8}WP','phosphonic_acid':r'40\s?%.{0,8}SL','copper_oxychloride':r'(85|62)\s?%.{0,8}WP','copper_hydroxide':r'77\s?%.{0,8}WP','cuprous_oxide':r'86\.2','sulfur':r'.','mancozeb':r'80\s?%.{0,8}WP','carbendazim':r'50\s?%.{0,8}WP','benomyl':r'50\s?%.{0,8}WP','hexaconazole':r'\b5\s?%.{0,8}SC','tebuconazole':r'43\s?%.{0,8}SC','flutriafol':r'.','prochloraz':r'45\s?%.{0,8}EC','azoxystrobin':r'25\s?%.{0,8}SC','trifloxystrobin':r'.','pyraclostrobin':r'.','penthiopyrad':r'.','trichoderma_spp':r'.','bacillus_subtilis':r'.'}
if __name__=='__main__':
    only=sys.argv[1:]
    for k,p in ING.items():
        if only and k not in only: continue
        if k in('carbosulfan','pyrazophos','chlorpyrifos'): continue
        rec=[r for r in R if re.search(p,r['text'][:200] if k!='sulfur' else r['text'][:200],re.I) and act(r)]
        if k=='sulfur': rec=[r for r in rec if re.search(r'\((sulphur|sulfur)\)|กำมะถัน|ซัลเฟอร์',r['text'],re.I)]
        single=[r for r in rec if '+' not in r['text'][:140]]
        pref=[r for r in single if re.search(REC[k],r['text'][:200])]
        print('##',k,'active',len(rec),'single',len(single),'recconc',len(pref))
        for r in (pref or single)[:4]:
            print('  ',r['no'],r['yr'],'p%d'%r['page'],r['text'][:260].replace('\n',' '),'|',r['ds'])
