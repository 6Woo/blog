# HiMelody (YoonDesign, SIL OFL 1.1; google/fonts ofl/himelody) -> static/fonts/himelody-subset.woff2
# usage: python3 scripts/subset-himelody.py /path/to/himelody.ttf   (needs fonttools+brotli)
import sys,glob
from fontTools import subset
from fontTools.ttLib import TTFont
chars=set(chr(i) for i in range(32,127))
# KS X 1001 hangul 2350
for hi in range(0xB0,0xC9):
    for lo in range(0xA1,0xFF):
        try: chars.add(bytes([hi,lo]).decode('euc-kr'))
        except: pass
for f in glob.glob('cards/*.html')+glob.glob('posts/*.md')+['build.mjs']:
    chars|=set(open(f,encoding='utf8').read())
chars={c for c in chars if not c.isspace() and c>=' '}
o=subset.Options();o.flavor='woff2';o.layout_features=['*']
f=TTFont(sys.argv[1]);cm=f.getBestCmap()
s=subset.Subsetter(o);s.populate(text=''.join(chars));s.subset(f);f.flavor='woff2'
f.save('static/fonts/himelody-subset.woff2')
miss=sorted(c for c in chars if ord(c) not in cm and ord(c)>126)
print('chars',len(chars),'missing in font',len(miss),''.join(miss)[:200])
