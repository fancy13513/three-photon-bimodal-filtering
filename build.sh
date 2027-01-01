set -eu
python - <<'PY'
s=open('paper.txt').read().splitlines()
for i,k in enumerate(['EN','ZH']):
    with open('HOM4-'+k+'.md','w') as f:
        for n,line in enumerate(s):
            if line.startswith('|'): continue
            if n+1<len(s) and s[n+1].startswith('|') and i: line=s[n+1][1:]
            print(line,file=f,end='\n\n')
PY
for k in HOM4-EN HOM4-ZH; do
pandoc "$k.md" -s -V geometry:margin=22mm -V papersize:a4 -V CJKmainfont="Noto Serif CJK SC" -o "$k.tex"
done
python render.py
