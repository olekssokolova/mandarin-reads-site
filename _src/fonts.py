import glob,subprocess,re,os
from fontTools.ttLib import TTFont
from fontTools.merge import Merger
from fontTools import subset
O='/home/claude/mandarin-reads-site/fonts';os.makedirs(O,exist_ok=True)
def mk(files,chars,out):
  parts=[]
  left=set(chars)
  for n,f in enumerate(files):
    F=TTFont(f);have=left&{chr(c) for c in F.getBestCmap()}
    if not have: continue
    left-=have
    o=subset.Options();o.layout_features=[];o.drop_tables+=['GSUB','GPOS','GDEF','vhea','vmtx','DSIG'];o.notdef_outline=True;o.glyph_names=False
    s=subset.Subsetter(o);s.populate(text=''.join(have));s.subset(F);F.flavor=None
    p=f'/tmp/p{n}.ttf';F.save(p);parts.append(p)
  M=Merger().merge(parts) if len(parts)>1 else TTFont(parts[0])
  M.flavor='woff2';M.save(f'{O}/{out}.woff2');print(out,len(parts),'missing',''.join(sorted(left)),os.path.getsize(f'{O}/{out}.woff2'))
A=lambda p:sorted(glob.glob(f'f/node_modules/@fontsource/{p}.woff2'))
lat=''.join(map(chr,range(32,127)))+'–—‘’“”…·«»'
cyr=lat+''.join(map(chr,range(0x410,0x450)))+'Ёё'
vi=lat+''.join(chr(c) for c in list(range(0xC0,0x100))+[0x102,0x103,0x110,0x111,0x128,0x129,0x168,0x169,0x1A0,0x1A1,0x1AF,0x1B0]+list(range(0x1EA0,0x1EFA)))
import gen_text
mk(A('outfit/files/outfit-latin*-700-normal'),lat,'outfit')
mk(A('rubik/files/rubik-latin-700-normal')+A('rubik/files/rubik-cyrillic-700-normal'),cyr,'rubik')
mk(A('be-vietnam-pro/files/be-vietnam-pro-latin-700-normal')+A('be-vietnam-pro/files/be-vietnam-pro-latin-ext-700-normal')+A('be-vietnam-pro/files/be-vietnam-pro-vietnamese-700-normal'),vi,'bevn')
mk(A('nanum-myeongjo/files/nanum-myeongjo-*-800-normal'),gen_text.ko()+lat,'myeongjo')
mk(A('ma-shan-zheng/files/ma-shan-zheng-*-400-normal'),'读万卷书行里路','brush')
