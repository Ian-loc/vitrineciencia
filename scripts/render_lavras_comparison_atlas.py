#!/usr/bin/env python3
"""Render dark Atlas reference-grid maps from the audited Lavras V3 rasters.
Dependencies: rasterio, fiona, numpy, matplotlib. No resampling of source data.
Usage: python render_lavras_comparison_atlas.py LST.tif MapBiomas.tif boundary.gpkg audit.csv output_dir
"""
import argparse, csv, hashlib, json
from pathlib import Path
import numpy as np
import rasterio
from rasterio.features import geometry_mask
import fiona
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
from matplotlib import patheffects

CLASSES = {
    3: ("Formação Florestal", "#1f8d49"), 4: ("Formação Savânica", "#7dc975"),
    9: ("Silvicultura", "#7a5900"), 12: ("Formação Campestre", "#d6bc74"),
    15: ("Pastagem", "#edde8e"), 21: ("Mosaico de Usos", "#ffefc3"),
    24: ("Área Urbanizada", "#d4271e"), 25: ("Outras Áreas não Vegetadas", "#db4d4f"),
    33: ("Rio, Lago e Oceano", "#2532e4"), 39: ("Soja", "#f5b3c8"),
    41: ("Outras Lavouras Temporárias", "#f54ca9"), 46: ("Café", "#d68fe2"),
    47: ("Citrus", "#9932cc"), 48: ("Outras Lavouras Perenes", "#e6ccff"),
}
# Fixed projected grid; cells A1–G7, top row is north. Not sampling units.
BOUNDS = (480000, 7630000, 515000, 7665000)
STEP = 5000
NODATA_COLOR = '#d3dce2'

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def load(path, geoms, resolution, row):
    with rasterio.open(path) as ds:
        assert ds.crs.to_epsg()==31983 and ds.transform.b==0 and ds.transform.d==0
        assert ds.transform.a==resolution and ds.transform.e==-resolution
        a=ds.read(1,masked=True)
        inside=geometry_mask(geoms,out_shape=ds.shape,transform=ds.transform,invert=True)
        valid=inside & ~np.ma.getmaskarray(a) & np.isfinite(a.data)
        assert int(inside.sum())==int(row['municipal_pixels']) and int(valid.sum())==int(row['valid_pixels_inside'])
        stats=[float(a.data[valid].min()),float(np.median(a.data[valid])),float(a.data[valid].max())]
        assert np.allclose(stats,[float(row[k]) for k in ('min','median','max')])
        b=ds.bounds
        assert BOUNDS[0]<=b.left and BOUNDS[1]<=b.bottom and BOUNDS[2]>=b.right and BOUNDS[3]>=b.top
        return a.data,inside,valid,(b.left,b.right,b.bottom,b.top),dict(shape=list(ds.shape),transform=list(ds.transform)[:6],bounds=list(b),nodata=ds.nodata,municipal=int(inside.sum()),valid=int(valid.sum()),statistics=stats,sha256=digest(path))

def draw_context(ax,geoms):
    left,bottom,right,top=BOUNDS
    for g in geoms:
        polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for poly in polys:
            for ring in poly:
                xy=np.array(ring); ax.plot(xy[:,0],xy[:,1],color='#a9c4ad',linewidth=.75,zorder=4)
    ax.set(xlim=(left,right),ylim=(bottom,top),aspect='equal')
    ax.set_xticks(np.arange(left,right+1,STEP));ax.set_yticks(np.arange(bottom,top+1,STEP))
    ax.grid(color='#acb5ae',alpha=.40,linestyle=(0,(2,3)),linewidth=.55,zorder=5)
    ax.tick_params(bottom=False,left=False,labelbottom=False,labelleft=False)
    for i,letter in enumerate('ABCDEFG'):
        ax.text(left+(i+.5)*STEP,top+440,letter,ha='center',va='bottom',size=10,color='#f2f1e7',weight='bold',clip_on=False)
        ax.text(left-440,top-(i+.5)*STEP,str(i+1),ha='right',va='center',size=10,color='#f2f1e7',weight='bold',clip_on=False)
    for spine in ax.spines.values():spine.set_color('#607779');spine.set_linewidth(.65)
    ax.plot([left+750,left+5750],[bottom+750,bottom+750],color='#f2f1e7',lw=2,zorder=6)
    ax.text(left+3250,bottom+1100,'5 km',ha='center',size=9,color='#f2f1e7',zorder=6,path_effects=[patheffects.withStroke(linewidth=2,foreground='#101716')])
    ax.annotate('N',xy=(.96,.96),xytext=(.96,.88),xycoords='axes fraction',ha='center',color='#f2f1e7',size=10,arrowprops={'arrowstyle':'-|>','color':'#f2f1e7','lw':1.2},zorder=6)

def render(data,geoms,thermal,output):
    a,inside,valid,extent,meta=data
    fig=plt.figure(figsize=(7,8.3),dpi=180,facecolor='#101716')
    # Identical map rectangle and projected extent, including after aspect enforcement.
    ax=fig.add_axes((.125,.25,.76,.76*7/8.3),facecolor='#263c31')
    plt.rcParams.update({'text.color':'#f2f1e7','axes.labelcolor':'#f2f1e7','xtick.color':'#f2f1e7','ytick.color':'#f2f1e7','font.family':'DejaVu Sans'})
    if thermal:
        title='Temperatura da superfície em Lavras'; subtitle='Landsat 8/9 · mediana de abril a julho de 2026'
        ax.imshow(np.ma.masked_where(~(inside & ~valid),inside),cmap=ListedColormap([NODATA_COLOR]),extent=extent,interpolation='nearest',origin='upper',vmin=0,vmax=1)
        im=ax.imshow(np.ma.masked_where(~valid,a),cmap='inferno',extent=extent,interpolation='nearest',origin='upper',vmin=18,vmax=44)
        bar=fig.colorbar(im,cax=fig.add_axes((.105,.188,.55,.019)),orientation='horizontal',ticks=[18,24,30,36,44]);bar.ax.set_title('Temperatura da superfície (°C)',loc='left',fontsize=9,pad=6);bar.ax.tick_params(labelsize=9,length=2)
        fig.legend(handles=[Patch(facecolor=NODATA_COLOR,edgecolor='#607779',label='Sem observação válida')],loc='lower left',bbox_to_anchor=(.105,.117),frameon=False,fontsize=9)
        foot='Grade e suporte térmico: 100 m · cobertura válida: 74,23%'
    else:
        title='Cobertura e uso da terra em Lavras';subtitle='MapBiomas Brasil · Coleção 11 · 2025'
        assert set(np.unique(a[valid]))==set(CLASSES)
        cols=[c for _,c in CLASSES.values()]
        ax.imshow(np.ma.masked_where(~valid,np.searchsorted(list(CLASSES),a)),cmap=ListedColormap(cols),norm=BoundaryNorm(np.arange(len(cols)+1)-.5,len(cols)),extent=extent,interpolation='nearest',origin='upper')
        fig.legend(handles=[Patch(facecolor=c,edgecolor='#505e60',linewidth=.45,label=n) for n,c in CLASSES.values()],loc='lower left',bbox_to_anchor=(.105,.075),ncol=2,frameon=False,fontsize=8.4,borderaxespad=0,handlelength=1.0,columnspacing=1.1)
        foot='Grade: 30 m · 100% dos pixels municipais classificados'
    draw_context(ax,geoms)
    fig.text(.105,.973,title,size=15.2,color='#f2f1e7',weight='bold',va='top')
    fig.text(.105,.935,subtitle,size=10.4,color='#c0cec3',va='top')
    fig.text(.105,.052,foot,size=9,color='#c0cec3')
    fig.text(.105,.030,'Quadrícula de localização de 5 km · SIRGAS 2000 / UTM 23S (EPSG:31983)',size=8.4,color='#c0cec3')
    fig.canvas.draw(); bbox=list(ax.get_position().bounds);fig.savefig(output,format='webp',pil_kwargs={'lossless':True,'method':6});plt.close(fig)
    return bbox

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['lst','landcover','boundary','audit','output_dir']:p.add_argument(name)
    args=p.parse_args();out=Path(args.output_dir);out.mkdir(parents=True,exist_ok=True)
    with fiona.open(args.boundary) as f:
        assert f.crs.to_epsg()==31983;geoms=[x['geometry'] for x in f];assert len(geoms)==1
        b=f.bounds; assert BOUNDS[0]<=b[0] and BOUNDS[1]<=b[1] and BOUNDS[2]>=b[2] and BOUNDS[3]>=b[3]
    with open(args.audit,encoding='utf-8') as f: rows=list(csv.DictReader(f))
    t=load(args.lst,geoms,100,next(r for r in rows if r['raster'].startswith('Landsat LST')))
    c=load(args.landcover,geoms,30,next(r for r in rows if r['raster'].startswith('MapBiomas C11')))
    a=render(t,geoms,True,out/'lavras-landsat-atlas.webp');b=render(c,geoms,False,out/'lavras-mapbiomas-atlas.webp')
    assert np.allclose(a,b), (a,b)
    report=dict(crs='EPSG:31983',bounds=BOUNDS,grid_m=STEP,grid='A1–G7, norte para cima; localização, não unidade amostral',map_axes=a,source_lst=t[-1],source_landcover=c[-1],boundary_sha256=digest(args.boundary),audit_sha256=digest(args.audit),resampling=False,source_counts_match=True,outputs={n:digest(out/n) for n in ['lavras-landsat-atlas.webp','lavras-mapbiomas-atlas.webp']})
    (out/'lavras_atlas_map_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
