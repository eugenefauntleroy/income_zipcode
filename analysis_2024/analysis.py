"""Selected Seattle-area household income screen, ACS 2020–2024.
All source cells are from official Census table-based summary files.
No customer-level data; no sales or demand model.
"""
import argparse, csv, hashlib, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent
GEO = ['98101','98102','98103','98109','98112','98122']
IDS = ['0100000US']+[f'860Z200US{x}' for x in GEO]
COLS=['geography','geo_id','households','households_moe','income_200k_plus','income_200k_plus_moe','median_income','median_income_moe']
SOURCES={'b19001.dat':'1af421b3b9d0f85dbd938cd518ad5d01c693fa2870f24e1089552ea5c1e6683f','b19013.dat':'b25a176b0e6c339b6f3a2a0d3d8446bf06f5f080b4395993ec9a8313efb1c229'}
def read_rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        rows={}
        for row in csv.DictReader(f,delimiter='|'):
            if row['GEO_ID'] in IDS:
                if row['GEO_ID'] in rows: raise ValueError('Duplicate source geography')
                rows[row['GEO_ID']]=row
    if set(rows)!=set(IDS):raise ValueError('Missing selected geography')
    return rows
def extract(source):
    for fn,sha in SOURCES.items():
        digest=hashlib.sha256()
        with (source/fn).open('rb') as f:
            for chunk in iter(lambda:f.read(1<<20),b''):digest.update(chunk)
        if digest.hexdigest()!=sha:raise ValueError(f'{fn}: unexpected source revision')
    a,b=read_rows(source/'b19001.dat'),read_rows(source/'b19013.dat')
    rows=[]
    for gid in IDS:
        rows.append(dict(zip(COLS,[('U.S.' if gid==IDS[0] else gid[-5:]),gid,a[gid]['B19001_E001'],a[gid]['B19001_M001'],a[gid]['B19001_E017'],a[gid]['B19001_M017'],b[gid]['B19013_E001'],b[gid]['B19013_M001']])))
    return rows
def pct_moe(n,n_m,d,d_m):
    if d<=0 or n<0 or n>d or min(n_m,d_m)<0:raise ValueError('Invalid estimate or MOE')
    p=n/d
    v=n_m*n_m-(p*d_m)**2
    # Census approximation for subset proportions, ratio fallback if negative.
    if v<0:v=n_m*n_m+(p*d_m)**2
    return 100*p,100*math.sqrt(v)/d
def validate(rows):
    if len(rows)!=len(IDS) or set(r['geo_id'] for r in rows)!=set(IDS):raise ValueError('Invalid geography coverage')
    out=[]
    for r in rows:
        if r['geography']!=('U.S.' if r['geo_id']==IDS[0] else r['geo_id'][-5:]):raise ValueError('Incorrect geography label')
        z={k:int(r[k]) for k in COLS[2:]}
        if min(z.values())<0 or z['households']<=0 or z['median_income']<=0:raise ValueError('Missing or suppressed cell')
        pp,moe=pct_moe(z['income_200k_plus'],z['income_200k_plus_moe'],z['households'],z['households_moe'])
        out.append({**r,**z,'share_200k_plus_pct':round(pp,4),'share_200k_plus_moe_pp':round(moe,4)})
    return out
def write_csv(path,rows,fields):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def render(rows,path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    plt.rcParams.update({'font.family':'DejaVu Sans','svg.hashsalt':'sae-acs2024','svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False})
    national=next(r for r in rows if r['geography']=='U.S.')
    local=sorted((r for r in rows if r['geography']!='U.S.'),key=lambda r:r['share_200k_plus_pct'],reverse=True)
    fig,ax=plt.subplots(figsize=(9,4.7),facecolor='#f8f6f0');ax.set_facecolor('#f8f6f0')
    y=list(range(len(local)));width=[r['share_200k_plus_pct'] for r in local];err=[r['share_200k_plus_moe_pp'] for r in local]
    ax.barh(y,width,xerr=err,color='#005348',height=.57,error_kw={'ecolor':'#be4625','capsize':4,'elinewidth':1.5})
    ax.invert_yaxis();ax.set_yticks(y,[r['geography'] for r in local]);ax.axvline(national['share_200k_plus_pct'],color='#bb4829',ls='--',label='U.S. estimate')
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=100));ax.set_xlim(0,max(x+y for x,y in zip(width,err))+9);ax.set_xlabel('Households at $200,000 or more (percent)')
    for i,r in enumerate(local):ax.text(width[i]+err[i]+.9,i,f"{width[i]:.1f}%",va='center',fontsize=10,color='#173c32')
    ax.grid(axis='x',alpha=.22);ax.set_axisbelow(True);ax.legend(loc='lower right',frameon=False)
    ax.set_title('Selected Seattle-area ZCTAs  |  Household income screen',loc='left',fontweight='bold',color='#004f44',pad=15)
    fig.text(.09,.025,'ACS 2020–2024 five-year estimates (2024 dollars). Orange whiskers: approximate 90% MOE.\nSelected areas are illustrative, not a representative sample of Seattle or a measure of purchase intent.',fontsize=9,color='#3c665d')
    fig.subplots_adjust(left=.1,right=.96,top=.86,bottom=.22)
    fig.savefig(path,format='svg',metadata={'Date':None});fig.savefig(path.with_suffix('.png'),dpi=180);plt.close(fig)
def main():
    p=argparse.ArgumentParser();p.add_argument('--source-dir',type=Path,help='Directory with exact downloaded b19001.dat and b19013.dat');p.add_argument('--output-dir',type=Path,default=ROOT/'outputs');args=p.parse_args()
    if args.source_dir:
        raw=extract(args.source_dir);write_csv(ROOT/'selected_zcta_2024.csv',raw,COLS)
    else:
        with (ROOT/'selected_zcta_2024.csv').open(newline='',encoding='utf-8') as f:raw=list(csv.DictReader(f))
    rows=validate(raw)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    write_csv(args.output_dir/'income_screen.csv',rows,COLS+['share_200k_plus_pct','share_200k_plus_moe_pp'])
    render(rows,args.output_dir/'income_screen.svg')
    print(f'Validated {len(rows)} source geographies; output {args.output_dir}')
if __name__=='__main__':main()
