import sys,re,datetime
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0,'.')
from flt import R,TODAY
ING={'thiamethoxam':'thiamethoxam','imidacloprid':'imidacloprid','dinotefuran':'dinotefuran','clothianidin':'clothianidin','acetamiprid':'acetamiprid','lambda_cyhalothrin':r'lambda[- ]?cyhalothrin','deltamethrin':'deltamethrin','beta_cyfluthrin':r'beta[- ]?cyfluthrin','carbaryl':'carbaryl','carbosulfan':'carbosulfan','diazinon':'diazinon','malathion':'malathion','chlorpyrifos':'chlorpyrifos','fipronil':'fipronil','flonicamid':'flonicamid','buprofezin':'buprofezin','pymetrozine':'pymetrozine','petroleum_oil':r'white oil|petroleum oil|mineral oil|paraffin','propargite':'propargite','amitraz':'amitraz','hexythiazox':'hexythiazox','metalaxyl':r'metalaxyl','fosetyl_aluminium':r'fosetyl','phosphonic_acid':r'phosphonic|phosphorous acid','copper_oxychloride':r'copper oxychloride','copper_hydroxide':r'copper hydroxide','cuprous_oxide':r'cuprous oxide','sulfur':r'sulphur|sulfur','mancozeb':'mancozeb','carbendazim':'carbendazim','benomyl':'benomyl','hexaconazole':'hexaconazole','tebuconazole':'tebuconazole','flutriafol':'flutriafol','prochloraz':'prochloraz','azoxystrobin':'azoxystrobin','trifloxystrobin':'trifloxystrobin','pyraclostrobin':'pyraclostrobin','pyrazophos':'pyrazophos','penthiopyrad':'penthiopyrad','trichoderma_spp':'trichoderma','bacillus_subtilis':r'bacillus subtilis'}
def act(r):
    ds=r['dates']
    if len(ds)<2 or r['after']: return None
    exp=datetime.date.fromisoformat(ds[1]) if ds[1] else None
    if len(ds)>=3: return False
    return exp is not None and exp>=TODAY
if __name__=='__main__':
    for k,p in ING.items():
        rec=[r for r in R if re.search(p,r['text'],re.I)]
        a=[r for r in rec if act(r)]
        print(k,len(rec),len(a))
