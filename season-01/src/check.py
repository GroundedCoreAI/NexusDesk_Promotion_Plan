from pathlib import Path
import xml.etree.ElementTree as ET
from collections import Counter
import re,subprocess as sp
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parents[1]
fonts={}
for wt,st in [(400,'Regular'),(700,'Bold')]:
    path,i=sp.check_output(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:style='+st],text=True).split('|')
    font=TTFont(path,fontNumber=int(i))
    fonts[wt]=(font.getBestCmap(),font['hmtx'],font['head'].unitsPerEm)
tot=[0,0]
files=[]
for i in range(1,21):
    count=[0,0]
    for b,folder in enumerate([root/f'EP{i:02}',root/f'EP{i:02}/visual']):
        for j in range(1,9):
            path=folder/f'{j:02}.svg'
            files.append(path.with_suffix('.jpg'))
            for e in ET.parse(path).getroot():
                if e.tag.endswith('image'):
                    assert (folder/e.get('{http://www.w3.org/1999/xlink}href')).exists(),path
                if not e.tag.endswith('text'):continue
                count[b]+=len(re.findall('[一-龥]',e.text))
                cmap,metrics,u=fonts[int(e.get('font-weight'))]
                w=sum(metrics[cmap[ord(c)]][0] for c in e.text)/u*float(e.get('font-size'))
                x=float(e.get('x'))-w*{'start':0,'middle':.5,'end':1}[e.get('text-anchor')]
                assert 25<=x and x+w<=695,(path,e.text)
                if len(e.text)>1 and e.text[0] in '。？，、！）」':print('punctuation',path,e.text)
        tot[b]+=count[b]
    print(i,*count)
    assert count[1]<count[0],count
print('total',*tot)
dims=Counter(sp.check_output(['identify','-ping','-format','%wx%h\\n',*map(str,files)],text=True).splitlines())
print(dims)
assert dims=={'1440x1920':320}
