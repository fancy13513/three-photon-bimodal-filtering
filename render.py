import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import re,fitz
mpl.rcParams.update({'pdf.fonttype':3,'mathtext.fontset':'stix'})
for k in ('HOM4-EN','HOM4-ZH'):
    with PdfPages(k+'.pdf') as pdf:
        for i,part in enumerate(open(k+'.md').read().split(r'\newpage')):
            fig=plt.figure(figsize=(600/72,850/72),dpi=72)
            ren=fig.canvas.get_renderer()
            fig.text(.08,.95,'QUANTUM OPTICS     /     THEORY NOTE                                      0'+str(i+1)+'     /     04',fontsize=9,color='#087374')
            y=765
            for p in part.strip().splitlines():
                if not p: continue
                if p.startswith('!'):
                    fig.add_axes([.16,(y-210)/850,.68,210/850]).imshow(plt.imread('bounds.png'))
                    plt.axis('off')
                    y-=210
                    continue
                p=re.sub(r'\[([^\]]+)\]\(https[^)]+\)',r'\1',p).replace('**','').replace('*','')
                display=p.startswith('$$')
                title=p.startswith('#')
                p=p.lstrip('# ').replace('$$','$').replace(r'\boxed{','{').replace(r'\le ',r'\leq ').replace(r'\ge ',r'\geq ').replace(r'\frac49',r'\frac{4}{9}').replace(r'\mathbb E',r'\mathbb{E}')
                p=p.replace('\\ge3','\\geq 3').replace('\\le1','\\leq 1').replace('\\ge2','\\geq 2')
                p=re.sub(r"\\(le|ge)(?![a-z])",r"\\\1q ",p)
                size=15 if title else 12 if display else 11.8
                prop=FontProperties(family='Noto Serif CJK JP' if k.endswith('ZH') else 'Liberation Serif',size=size,weight='bold' if title else 'normal')
                line=''
                def put(line):
                    global y
                    fig.text(.5 if display else .08,y/850,line,ha='center' if display else 'left',fontproperties=prop,color='#006560' if title or display else '#192f44')
                    y-=31 if display else 23 if title else 19
                for token in re.findall(r'\$[^$]+\$|[a-zA-Z0-9]+|.',p):
                    if ren.get_text_width_height_descent(line+token,prop,'$' in line+token)[0]>498:
                        put(line)
                        line=''
                    line=(line+token).lstrip()
                if display:y-=8
                put(line)
                y-=8
            print(k,i,y)
            pdf.savefig(fig)
            plt.close(fig)
    doc=fitz.open(k+'.pdf')
    for i,x in enumerate(doc):
        x.get_pixmap(matrix=fitz.Matrix(.46,.46)).save('../'+k+str(i)+'.png')
