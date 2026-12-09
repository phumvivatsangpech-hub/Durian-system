import json
names=['mueang','saming','borai','laemngop','khlongyai']
D={n:json.load(open(f'f_{n}.json')) for n in names}
t=D['mueang']['hourly']['time']
print('prob sample', {n:D[n]['hourly']['precipitation_probability'][:30] for n in ['mueang','borai']})
print({k:v for k,v in D['mueang'].items() if k!='hourly'}.keys())
# morning window 2026-12-10 06:00-09:00 ; compute dewpoint-based wet bulb delta T (Stull 2011) per hour
import math
def tw(T,RH):
    return T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)+0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035
for lab,s,e in (('2026-12-10 06-09',t.index('2026-12-10T06:00'),t.index('2026-12-10T09:00')+1),('2026-12-09 17-20',t.index('2026-12-09T17:00'),t.index('2026-12-09T20:00')+1)):
    print(lab)
    for n in names:
        H=D[n]['hourly']
        sp=[H['wind_speed_10m'][i] for i in range(s,e)]
        g=[H['wind_gusts_10m'][i] for i in range(s,e)]
        rh=[H['relative_humidity_2m'][i] for i in range(s,e)]
        dt_=[H['temperature_2m'][i]-tw(H['temperature_2m'][i],H['relative_humidity_2m'][i]) for i in range(s,e)]
        pr=sum(H['precipitation'][i] for i in range(s,e))
        print(n,'wind',min(sp),max(sp),'gust',min(g),max(g),'RH',min(rh),max(rh),'DeltaT',round(min(dt_),1),round(max(dt_),1),'rain',round(pr,1))
# whole-window delta T range
s=t.index('2026-12-09T10:00')
for n in names:
    H=D[n]['hourly']
    d=[H['temperature_2m'][i]-tw(H['temperature_2m'][i],H['relative_humidity_2m'][i]) for i in range(s,s+24)]
    print(n,'DeltaT 24h',round(min(d),1),round(max(d),1))
# total rain through 24h and hours with rain>=1mm
for n in names:
    H=D[n]['hourly']['precipitation'][s:s+24]
    print(n,'hours>=1mm',[t[s+i][-5:] for i,x in enumerate(H) if x>=1], 'hours>=0.1',sum(x>=0.1 for x in H))
