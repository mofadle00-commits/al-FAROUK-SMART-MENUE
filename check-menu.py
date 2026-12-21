import pathlib,re,collections
root=pathlib.Path('outputs/alfaroukbutcher-site')
menu=(root/'المنيو واقسامة.txt').read_text(encoding='utf-8')
app=(root/'app.js').read_text(encoding='utf-8')
categories=re.search(r'const CATEGORIES=(\[.*?\]);const PRODUCTS=',app).group(1)
cat_names=re.findall(r'"([^"]+)"',categories)
product_block=re.search(r'const PRODUCTS=(\[.*?\]);const WEIGHTS=',app).group(1)
products=[(name,cat_names[int(cat)],None if price=='null' else int(price)) for name,cat,price in re.findall(r'name:"([^"]+)",category:CATEGORIES\[(\d+)\],price:(null|\d+)',product_block)]
source=[]; group=None
for raw in menu.splitlines():
 line=raw.strip()
 if line.startswith('الضاني'): group='الضاني'; continue
 if line.startswith('لحوم كندوز صغير 3'): group='لحوم بتلو'; continue
 if line.startswith('المصنعات'): group='المصنعات واللحم الفاخر'; continue
 if line.startswith('1:') and 'جاموسي شباب' in line: group='لحم جاموسي شباب'; continue
 if line.startswith('لحم كندوز صغير 5'): group='لحم كندوز صغير'; continue
 if line.startswith('كبد 6'): group='كبد'; continue
 m=re.match(r'(.+?)(\d+)\s*ج?$',line)
 if m and group: source.append((m.group(1).strip(),group,int(m.group(2))))
 elif line.startswith('حلويات') and group=='الضاني': source.append(('حلويات',group,None))
def norm(s):
 s=s.replace('ليه','لية').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ا').replace('ى','ي')
 return re.sub(r'\s+','',s)
rename={'فخدا ضاني':'فخدة ضاني','رياش':'ريش'}
source=[(rename.get(n,n),g,p) for n,g,p in source]
sc=collections.Counter((norm(n),g,p) for n,g,p in source)
pc=collections.Counter((norm(n),g,p) for n,g,p in products)
print(f'products={len(products)} source_entries={len(source)} product_price_pairs_match={sc==pc} categories={len(cat_names)}')
if sc!=pc:
 print('source_only',list((sc-pc).elements()))
 print('app_only',list((pc-sc).elements()))

