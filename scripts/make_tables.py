from pathlib import Path
import json, csv, math

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / 'tables'
OUT.mkdir(parents=True, exist_ok=True)

def texnum(s):
    if s is None: return r'---'
    return '$' + str(s).replace(',', '{,}').replace('−', '-') + '$'

oes = json.loads((BASE/'data/oes_data.json').read_text())
for key, stem, labels in [('O-031','oes_fe',['Fe-1','Fe-2','Fe-3']),('O-024','oes_cu',['Cu-1','Cu-2'])]:
    rows = oes[key]
    elements = list(rows['1'])
    half = math.ceil(len(elements)/2)
    n = len(labels)
    spec = 'l'+'r'*n+r'@{\hspace{7mm}}'+'l'+'r'*n
    lines = [r'\begin{tabular}{@{}'+spec+r'@{}}',r'\toprule', ' & '.join(['Element']+labels+['Element']+labels)+r'\\',r'\midrule']
    for i in range(half):
        cells=[]
        for j in [i,i+half]:
            if j<len(elements):
                el=elements[j];cells += [el]+[texnum(rows[str(k)][el]) for k in range(1,n+1)]
            else: cells += ['']*(n+1)
        lines.append(' & '.join(cells)+r'\\')
    lines += [r'\bottomrule',r'\end{tabular}']
    (OUT/(stem+'.tex')).write_text('\n'.join(lines))

xrf=json.loads((BASE/'data/xrf_data.json').read_text())
for nums,stem,els in [([3,4,5,6],'xrf_s2',['Cu','Zn','Sn','Pb','Ni','Fe','Al']),([7,8],'xrf_s3',['Cu','Zn','Al','Sn','Pb','Fe']),([9,10],'xrf_pulver',['Cu','Fe','Mn','Mg','Cr','Zn','Ti','Si','Al'])]:
    rs=[xrf[i-1] for i in nums]
    lines=[r'\begin{tabular}{@{}l'+'r'*len(rs)+r'@{}}',r'\toprule','Element & '+' & '.join('F'+str(i) for i in nums)+r'\\',r'\midrule']
    for el in els:
        lines.append(el+' & '+' & '.join(texnum(r['values'].get(el)) for r in rs)+r'\\')
    lines += [r'\midrule','Zeit [s] & '+' & '.join(str(r['time_s']) for r in rs)+r'\\','Zählrate [cps] & '+' & '.join(str(r['cps']) for r in rs)+r'\\',r'\bottomrule',r'\end{tabular}']
    (OUT/(stem+'.tex')).write_text('\n'.join(lines))

reference={
 'C':['0,0205','0,0009'],'Si':['0,488','0,0101'],'Mn':['1,902','0,0391'],
 'P':['0,0251','0,0024'],'S':['0,0256','0,0024'],'Cr':['16,63','0,0269'],
 'Mo':['2,112','0,0184'],'Ni':['10,99','0,0868'],'Al':['0,0094','0,0028'],
 'Co':['0,244','0,0030'],'Cu':['0,252','0,0050'],'Nb':['0,0074','0,0034'],
 'Ti':['0,137','0,0053'],'V':['0,0611','0,0039']}
info={'W':'0,0180','Pb':'0,0008','Sn':'0,0094','As':'0,0231','Ca':'0,0005','B':'0,0047','N':'0,0230'}
(BASE/'data/xrf_reference.json').write_text(json.dumps({'source':'X-008, X-015','material':'TAZ-006 / 1.4571','certified_mass_percent_C95':reference,'information_only_mass_percent':info},ensure_ascii=False,indent=2))
lines=[r'\begin{tabular}{@{}lrrrrrr@{}}',r'\toprule',r'Element & Zertifikat & $C_{95}$ & F1: Al & $\Delta$F1 & F2: Ni & $\Delta$F2\\',r'\midrule']
for el in ['Fe','Cr','Mo','Ni','Co','Cu','Nb','Ti','V']:
    ref,ci=reference.get(el,[None,None]);vals=[xrf[i]['values'].get(el) for i in [0,1]]
    dif=[]
    for v in vals:
        if v is not None and ref is not None:
            d=float(v.replace(',','.'))-float(ref.replace(',','.'))
            dif.append(f'{d:+.4f}'.replace('.',','))
        else:dif.append(None)
    lines.append(' & '.join([el,texnum(ref),texnum(ci),texnum(vals[0]),texnum(dif[0]),texnum(vals[1]),texnum(dif[1])])+r'\\')
lines += [r'\bottomrule',r'\end{tabular}']
(OUT/'xrf_reference.tex').write_text('\n'.join(lines))

data=BASE/'data';data.mkdir(exist_ok=True)
with (data/'OES_Einzelwerte.csv').open('w',newline='') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Quelle','Messzeile','Element','Anzeige','Einheit'])
    for key,rs in oes.items():
        for row,values in rs.items():
            for el,v in values.items():w.writerow([key,row,el,v,'Massen-%'])
with (data/'XRF_Auswertungen.csv').open('w',newline='') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Quelle','Probe','Element','Anzeige','Einheit','Zeit_s','Total_cps','Filterbeschriftung'])
    for r in xrf:
        for el,v in r['values'].items():w.writerow([r['source_id'],r['sample'],el,v,r['unit'],r['time_s'],r['cps'],r['filter_label']])

