"""Genera los CSV para Power BI. Se detiene si un control no cuadra."""
import csv, json, datetime as dt, collections as c, pathlib
B=pathlib.Path(__file__).resolve().parent.parent; F=B/'fuentes'; O=B/'datos'; O.mkdir(exist_ok=True)
COD=dict(zip('AMAZONAS|ANCASH|APURIMAC|AREQUIPA|AYACUCHO|CAJAMARCA|CALLAO|CUSCO|HUANCAVELICA|HUANUCO|ICA|JUNIN|LA LIBERTAD|LAMBAYEQUE|LIMA|LORETO|MADRE DE DIOS|MOQUEGUA|PASCO|PIURA|PUNO|SAN MARTIN|TACNA|TUMBES|UCAYALI'.split('|'),[f'{i:02d}' for i in range(1,26)]))
NOM={v:k for k,v in COD.items()}
CIU={'01':('Bagua',-5.63311,-78.53431),'02':('Chimbote',-9.07508,-78.59373),'06':('Jaén',-5.70729,-78.80785),'07':('Ventanilla',-11.87528,-77.11833),'08':('Quillabamba',-12.86334,-72.69306),'10':('Tingo María',-9.29532,-75.99574),'11':('Ica',-14.07538,-75.73422),'12':('La Merced',-11.06146,-75.33505),'13':('Trujillo',-8.11599,-79.02998),'14':('Chiclayo',-6.77008,-79.85495),'15':('Comas',-11.95,-77.06667),'16':('Yurimaguas',-5.90181,-76.12234),'17':('Puerto Maldonado',-12.58946,-69.19948),'20':('Piura',-5.18192,-80.65715),'22':('Tarapoto',-6.50139,-76.36556),'24':('Tumbes',-3.55592,-80.44258),'25':('Pucallpa',-8.37915,-74.55387)}
def ini(a,s):
    j=dt.date(a,1,4); return j-dt.timedelta((j.weekday()+1)%7)+dt.timedelta(7*(s-1))
def ok(n,a,b):
    print('OK ' if a==b else 'FALLA',n,a,b)
    if a!=b: raise SystemExit('Control fallido: '+n)
def out(n,h,rows):
    rows=list(rows)
    with open(O/n,'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f); w.writerow(h); w.writerows(rows)
    print(f'     {n}: {len(rows)} filas')
def tab(n): return {l.split('|')[0]:list(map(int,l.split('|')[1].split())) for l in (F/n).read_text(encoding='utf-8').strip().split('\n')}
ok('SE18-2026 = 3 al 9 de mayo (boletín DIRIS Lima Centro)',(ini(2026,18),ini(2026,18)+dt.timedelta(6)),(dt.date(2026,5,3),dt.date(2026,5,9)))
def grupo(e,t):
    e=int(e) if t=='A' else 0
    return '1. Niño (0-11)' if e<12 else '2. Adolescente (12-17)' if e<18 else '3. Joven (18-29)' if e<30 else '4. Adulto (30-59)' if e<60 else '5. Adulto mayor (60+)'
GR={'A97.0':'Sin signos de alarma','A97.1':'Con signos de alarma','A97.2':'Grave'}
det=c.Counter(); sem=c.Counter(); anio=c.Counter(); da=c.Counter(); dist={}; raro=0
for r in csv.DictReader(open(F/'dengue_2000_2025_original.csv',encoding='utf-8',newline='')):
    a,s=int(r['ano']),int(r['semana']); u=r['ubigeo']
    anio[a]+=1
    if a<2017: continue
    if r['tipo_edad']=='A' and int(r['edad'])>110: raro+=1
    if u[:2]!=COD[r['departamento']]: raise SystemExit('ubigeo no coincide '+u)
    dist[u]=(u,r['distrito'].replace('\ufffd','Ñ'),r['provincia'].replace('\ufffd','Ñ'),u[:2])
    f=ini(a,s); det[f,a,s,u,GR[r['diagnostic']],r['sexo'],grupo(r['edad'],r['tipo_edad']),{'C':'Confirmado','P':'Probable'}[r['tipo_dx']]]+=1
    sem[u[:2],a,s]+=1; da[r['departamento'],a]+=1
print('     edades > 110 años:',raro)
ok('total nacional 2017-2019 vs SE49 p.19',[anio[a] for a in (2017,2018,2019)],[68290,4698,15287])
an=tab('SE49_anual_2020-2025.txt')
for i,a in enumerate(range(2020,2026)):
    dif={k:(da[k,a],v[i]) for k,v in an.items() if da[k,a]!=v[i]}
    ok(f'casos por dep. {a} vs CDC',dif,{'CAJAMARCA':(6305,6304)} if a==2025 else {})
ok('detalle = total CSV 2017-2025',sum(det.values()),sum(v for k,v in anio.items() if k>=2017))
w=[(d,ini(a,s),a,s,n,'CSV Datos Abiertos','Consolidado') for (d,a,s),n in sorted(sem.items())]
sumas=[]
for n,i0,s0,s1,e in (('SE19_semanas_01-19.txt',0,1,15,'Preliminar (corregido después a la baja)'),('SE34_semanas_16-34.txt',1,16,34,'Preliminar (corregido después a la baja)'),('SE49_semanas_35-49.txt',1,35,49,'Provisional')):
    t=tab(n); T=t.pop('TOTAL'); m=0
    for i,x in enumerate(T): ok(f'{n} col {i}',sum(v[i] for v in t.values()),x)
    for k,v in t.items():
        ok(f'{n} {k}',sum(v[:-1]),v[-1])
        for s in range(s0,s1+1):
            q=v[i0+s-s0]; m+=q
            w.append((COD[k],ini(2026,s),2026,s,q,'CDC-MINSA '+n[:4],e if s!=49 else 'Provisional (semana incompleta)'))
    sumas.append(m)
print('     suma semanal 2026',sumas,sum(sumas),'| oficial SE49 170988')
out('casos_semana.csv',['id_departamento','fecha_inicio_semana','anio','semana','casos','fuente','estado'],w)
out('casos_detalle_2017_2025.csv',['fecha_inicio_semana','anio','semana','ubigeo','gravedad','sexo','grupo_edad','tipo_diagnostico','casos'],[(*k,v) for k,v in sorted(det.items())])
t=tab('SE49_semanas_35-49.txt'); T=t.pop('TOTAL')
rel=dict(LAMBAYEQUE=(80,8),PIURA=(18,9),LIMA=(9,12),ANCASH=(11,8),UCAYALI=(8,1),LORETO=(4,3),AMAZONAS=(6,0),CUSCO=(3,0),PASCO=(3,0),JUNIN=(2,1),ICA=(0,2),CALLAO=(1,0),TUMBES=(1,0)); rel.update({'LA LIBERTAD':(42,3),'SAN MARTIN':(20,1),'MADRE DE DIOS':(14,1)})
ok('defunciones 2026 por dep.',tuple(map(sum,zip(*rel.values()))),(222,49))
out('resumen_2026_departamento.csv',['id_departamento','casos_oficial_SE49','defunciones_relacionadas','defunciones_en_investigacion'],[(COD[k],v[-1],*rel.get(k,(0,0))) for k,v in t.items()])
mes=[(2,0),(7,0),(5,0),(7,0),(11,0),(5,0),(8,0),(14,0),(12,0),(33,1),(81,17),(37,31)]
ok('defunciones 2026 por mes',tuple(map(sum,zip(*mes))),(222,49))
# SE49 p.20: edad y sexo se publican por separado (sin cruce); % publicado como segundo control
edad=[('1. Niño (0-11)',46,6,19.2),('2. Adolescente (12-17)',15,3,6.6),('3. Joven (18-29)',32,6,14.0),('4. Adulto (30-59)',52,11,23.2),('5. Adulto mayor (60+)',77,23,36.9)]
sexo=[('F',131,30,59.4),('M',91,19,40.6)]
for n,v in (('edad',edad),('sexo',sexo)):
    ok(f'defunciones 2026 por {n}',(sum(x[1] for x in v),sum(x[2] for x in v)),(222,49))
    ok(f'defunciones 2026 por {n}: % publicado',[round((x[1]+x[2])/271*100,1) for x in v],[x[3] for x in v])
out('defunciones_2026_edad.csv',['grupo_edad','defunciones_relacionadas','defunciones_en_investigacion'],[x[:3] for x in edad])
out('defunciones_2026_sexo.csv',['sexo','defunciones_relacionadas','defunciones_en_investigacion'],[x[:3] for x in sexo])
out('defunciones_2026_mes.csv',['mes_inicio','defunciones_relacionadas','defunciones_en_investigacion'],[(dt.date(2026,i+1,1),*m) for i,m in enumerate(mes)])
out('resumen_nacional_anual.csv',['anio','casos_anio_completo','defunciones_anio_completo','casos_hasta_SE49','defunciones_hasta_SE49'],[(2020,47932,86,42796,78),(2021,44791,43,41634,40),(2022,63217,86,60344,82),(2023,256641,444,253202,440),(2024,271531,261,268542,255),(2025,35852,56,34527,53),(2026,'','',170988,271)])
cl=[];K={}
for k,(n,la,lo) in CIU.items():
    d=json.load(open(F/'era5'/f'{k}.json'))['daily']; ix={x:i for i,x in enumerate(d['time'])}
    for a in range(2017,2027):
        for s in range(1,(ini(a+1,1)-ini(a,1)).days//7+1):
            f=ini(a,s); I=[ix.get(str(f+dt.timedelta(j))) for j in range(7)]
            if None in I: continue
            g=lambda v:[d[v][i] for i in I]
            if any(x is None for v in d if v!='time' for x in g(v)): continue
            m=lambda v:round(sum(g(v))/7,2)
            r=(k,f,a,s,m('temperature_2m_mean'),m('temperature_2m_max'),m('temperature_2m_min'),round(sum(g('precipitation_sum')),1),m('relative_humidity_2m_mean')); cl.append(r);K[k,a,s]=r
out('clima_semana.csv',['id_departamento','fecha_inicio_semana','anio','semana','temp_media_c','temp_max_c','temp_min_c','lluvia_mm','humedad_pct'],cl)
ok('clima: semanas por ciudad iguales',len({n for n in c.Counter(r[0] for r in cl).values()}),1)
print('     clima de',min(r[1] for r in cl),'a',max(r[1] for r in cl))
out('dim_departamento.csv',['id_departamento','departamento','ciudad_clima','latitud','longitud'],[(k,n,*CIU.get(k,('','',''))) for k,n in NOM.items()])
out('dim_distrito.csv',['ubigeo','distrito','provincia','id_departamento'],sorted(dist.values()))
M='Enero Febrero Marzo Abril Mayo Junio Julio Agosto Setiembre Octubre Noviembre Diciembre'.split()
cal=[]
for a in range(2017,2027):
    for s in range(1,(ini(a+1,1)-ini(a,1)).days//7+1): 
        f=ini(a,s); 
        for j in range(7): x=f+dt.timedelta(j); cal.append((x,x.year,x.month,M[x.month-1],a,s,f))
out('dim_calendario.csv',['fecha','anio','mes_num','mes','anio_epi','semana_epi','fecha_inicio_semana'],cal)
fc={r[0] for r in cal}; ok('fechas de casos en calendario',{x[1] for x in w}-fc,set())
# exploración: correlación de Spearman semanal 2017-2025, lluvia acumulada 4 sem., desfase en semanas
def rk(x):
    o=sorted(range(len(x)),key=x.__getitem__);r=[0]*len(x);i=0
    while i<len(o):
        j=i
        while j+1<len(o) and x[o[j+1]]==x[o[i]]: j+=1
        for q in o[i:j+1]: r[q]=(i+j)/2
        i=j+1
    return r
def cor(a,b):
    a,b=rk(a),rk(b);n=len(a);x=sum(a)/n;y=sum(b)/n
    return sum((p-x)*(q-y) for p,q in zip(a,b))/(sum((p-x)**2 for p in a)*sum((q-y)**2 for q in b))**.5
for k in ('20','14','13','15','24','22','16','11'):
    L=[r for r in cl if r[0]==k and r[2]<2026]; y=[sem[k,r[2],r[3]] for r in L]; R=[]
    for g in (0,4,8,12,16):
        i0=20; tt=[sum(L[i-g-j][4] for j in range(4))/4 for i in range(i0,len(L))]; ll=[sum(L[i-g-j][7] for j in range(4)) for i in range(i0,len(L))]
        R.append((g,round(cor(tt,y[i0:]),2),round(cor(ll,y[i0:]),2)))
    print('corr',NOM[k],'(desfase, temp, lluvia)',R)
