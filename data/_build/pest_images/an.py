import json,sys,datetime as dt,math
d=json.load(open(sys.argv[1]))
names=["Mueang Trat","Khao Saming","Bo Rai","Laem Ngop","Khlong Yai"]
for t in (1796752800,1796774977,1796774455,1796778626,1796778486):
    print(t, dt.datetime.fromtimestamp(t,dt.timezone.utc))
vars_=["temperature_2m","relative_humidity_2m","dew_point_2m","precipitation","precipitation_probability","wind_speed_10m","wind_gusts_10m","wind_direction_10m","cloud_cover"]
for m in ("ecmwf_ifs","ecmwf_ifs025"):
    print("=====",m)
    for i,p in enumerate(d):
        h=p["hourly"]
        nn={v:sum(x is None for x in h[v+"_"+m]) for v in vars_}
        print(names[i],"grid",p["latitude"],p["longitude"],"elev",p["elevation"],"nulls",{k:v for k,v in nn.items() if v})
T=d[0]["hourly"]["time"]
m="ecmwf_ifs"
for v in vars_:
    print("==",v)
    for k,t in enumerate(T):
        row=[p["hourly"][v+"_"+m][k] for p in d]
        if None in row: print(t[5:],row); continue
        print(t[5:],row,"spread",round(max(row)-min(row),1))
