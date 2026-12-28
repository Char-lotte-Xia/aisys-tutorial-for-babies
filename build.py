# -*- coding: utf-8 -*-
"""Render the reading guides and validate the resulting archive."""
import argparse, base64, hashlib, html, json, re, unicodedata, zipfile
from pathlib import Path
from urllib.request import urlopen
import fitz
from review import render_review

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
mode=parser.add_mutually_exclusive_group()
mode.add_argument('--web',action='store_true',help='Render lazy-loaded slide images for GitHub Pages')
mode.add_argument('--slides',action='store_true',help='Include locally rendered course slides')
parser.add_argument('--reuse',type=Path,help='Previous site slides directory, keyed by the source manifest')
parser.add_argument('--cache',type=Path,default=root/'cache')
parser.add_argument('--output',type=Path,default=root/'dist')
scope=parser.add_mutually_exclusive_group()
scope.add_argument('--index-only',action='store_true',help='Reuse rendered books and refresh the index, review and bundle')
scope.add_argument('--only',nargs='+',type=int,choices=range(1,15))
args=parser.parse_args()
path=args.output/'人工智能系统精读'
path.mkdir(parents=True,exist_ok=True)
if args.web:
 (path/'slides').mkdir(exist_ok=True)
reuse=None
if args.web:
 manifest=(root/'sources.txt').read_bytes()
 if args.reuse and (args.reuse/'sources.txt').is_file() and (args.reuse/'sources.txt').read_bytes()==manifest:
  reuse=args.reuse
 (path/'slides'/'sources.txt').write_bytes(manifest)
sources=[s.split() for s in (root/'sources.txt').read_text().splitlines()]
base_url='https://syfeng.net/assets/teaching/system-for-ai/2026/'

def lines(i):
 return (root/'notes'/f'{i:02}.txt').read_text(encoding='utf-8').splitlines()

# Slide numbers and recording numbers diverge from the second CUDA session.
classroom={}
sessions={}
for row in (root/'notes/classroom.txt').read_text().splitlines():
 if not row.strip() or row.startswith('#'): continue
 book,page,lesson,stamp,kind,topic,explanation=row.split('|')
 key=int(book),int(page)
 assert re.fullmatch(r'[0-2]\d:[0-5]\d:[0-5]\d',stamp) and 1<=int(lesson)<=14
 assert kind in ('课堂讲解','课堂问答','考试提示','范围提醒','课堂重点')
 label=f'{kind} · 第{int(lesson)}次课 {stamp} · {topic}'
 entries=classroom.setdefault(key,[])
 entries.append((label,explanation))
 sessions.setdefault(int(lesson),[]).append((stamp,kind,topic,*key,len(entries)))

def render(number,filename,title0,digest):
 name=f'{number:02}-'+title0
 url=base_url+filename
 groups=[]
 data=[]
 for line in lines(number):
  if line.startswith('@'):
   groups.append((len(data)+1,' '*6+line[1:]))
   continue
  t,b,q,a=line.split('|')
  assert all((t,b,q,a)) and '/' in b
  data.append(t+'\n'+b.replace('/','\n')+'\n?'+q+'|'+a)
 src=None
 if (args.slides or args.web) and not reuse:
  args.cache.mkdir(parents=True,exist_ok=True)
  f=args.cache/filename
  if not f.is_file():
   with urlopen(url,timeout=90) as response:
    raw=response.read()
   if hashlib.sha256(raw).hexdigest()!=digest: raise ValueError('Source changed: '+filename)
   f.write_bytes(raw)
  if hashlib.sha256(f.read_bytes()).hexdigest()!=digest: raise ValueError('Check source version: '+filename)
  src=fitz.open(f)
  assert len(src)==len(data)
 pdf=fitz.open()
 out='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BOOK · TOTAL 页零基础伴读</title><style>
 *{box-sizing:border-box}body{margin:0;background:#f6f6f1;color:#183448;font:18px/1.9 system-ui,"PingFang SC",sans-serif}nav{position:sticky;top:0;background:#143146;color:white;display:flex;gap:14px;justify-content:center;align-items:center;padding:12px;z-index:3}select{font:inherit;max-width:42vw;border-radius:5px;padding:5px}a{color:#047772}nav a{color:white;text-decoration:none}main{max-width:900px;margin:auto;padding:0 5% 10vh;box-sizing:content-box}article,header{scroll-margin-top:85px;border-bottom:1px solid #acc2c3;padding:42px 0}h1,h2{line-height:1.4;margin:12px 0 24px}small{color:#09746c;font-weight:bold;letter-spacing:1px}img{width:100%;aspect-ratio:16/9;object-fit:contain;display:block;cursor:zoom-in;box-shadow:0 4px 16px #18344814}img:fullscreen{object-fit:contain;background:white;cursor:zoom-out}details{background:#e1efea;border-left:4px solid #12796e;padding:16px 20px}summary{cursor:pointer;font-weight:650}footer{margin-top:20px;display:flex;justify-content:space-between;font-size:16px}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px}section a{background:white;text-decoration:none;padding:12px} @media(max-width:600px){body{font-size:16px}nav{gap:10px}article{padding:28px 0}}
 </style><nav><a href="#top">本讲</a><a href="index.html">全册</a><select aria-label="跳转原页" onchange="location.hash=this.value"><option value="top">选择页码</option>OPTIONS</select><a href="'''+url+'''">原文</a></nav><main><header id="top"><small>人工智能系统　/　NUM　　Siyuan Feng · 上海创智学院</small>
<h1>BOOK · 零基础伴读</h1>先看原图，再读下面的中文拆解。点击图片可放大，先自己回答绿色框里的问题，再点击展开答案。<p>建议按下面的小节学，每次能用自己的话讲出一张图就好。例题和自测是补充练习，数据、接口和模型以课件为准，代码未在设备上实测。</p><section>'''
 
 out+=''.join(f'<a href="#p{i}">第 {i} 页起 · {t}</a>' for i,t in groups)+'</section></header>'
 out=out.replace('BOOK',name).replace('NUM',name[:2]).replace('TOTAL',str(len(data)))
 if not src and not reuse:
  out=out.replace('先看原图，再读下面的中文拆解。点击图片可放大，','点击每页的原课件链接可对照学习。')
 opts=''
 for n,s in enumerate(data,1):
  title,*ps,qa=s.splitlines();q,a=qa[1:].split('|');q,a=html.escape(q),html.escape(a);g=[v for i,v in groups if n>=i][-1]
  body=''
  for paragraph in ps:
   safe=html.escape(paragraph)
   if paragraph.startswith(('课堂重点　','复习提示　','范围提醒　')):
    body+=f'<p style="background-color:#fff2c8;color:#674006;padding:6pt 8pt;border-left:3pt solid #ca8500">{safe}</p>'
   else:
    body+=f'<p>{safe}</p>'
  extra=classroom.get((number,n),[])
  panel=''
  for slot,(label,explanation) in enumerate(extra,1):
   color='#943910' if label.startswith(('考试提示','范围提醒')) else '#115976'
   panel+=f'<details id="p{n}-note{slot}" class="lecture" style="scroll-margin-top:100px;border-left:4px solid {color};background:#f6f8fa;color:{color};padding:12px 16px;margin:14px 0"><summary>{html.escape(label)}</summary><p style="color:#183448">{html.escape(explanation)}</p></details>'
  opts+=f'<option value="p{n}">{n:02}　{html.escape(title)}</option>'
  if src or reuse:
   if reuse:
    jpeg=(reuse/f'{number:02}-{n:03}.jpg').read_bytes()
   else:
    jpeg=src[n-1].get_pixmap(matrix=fitz.Matrix(1360/src[n-1].rect.width,1360/src[n-1].rect.width)).tobytes('jpg',jpg_quality=82)
   if args.web:
    image_url=f'slides/{number:02}-{n:03}.jpg'
    (path/image_url).write_bytes(jpeg)
   else:
    image_url='data:image/jpeg;base64,'+base64.b64encode(jpeg).decode()
   visual=f'''<img loading="lazy" alt="原课件第 {n} 页" onclick="document.fullscreenElement?document.exitFullscreen():this.requestFullscreen?this.requestFullscreen():this.style.width=this.style.width===&quot;180%&quot;?&quot;100%&quot;:&quot;180%&quot;" src="{image_url}">'''
  else:
   visual=f'<a href="{url}#page={n}" target="_blank" rel="noopener">对照原课件第 {n} 页 ↗</a>'
  nxt=f'<a href="#p{n+1}">下一页 →</a>' if n<len(data) else '<a href="#top">回到开头</a>'
  out+=f'''<article id="p{n}"><small>第 {n:02} / {len(data)} 页　 ·　{g[6:]}</small><h2>{html.escape(title)}</h2>{visual}{body}{panel}<details><summary>自测　{q}</summary>{a}</details><footer><a href="{url}#page={n}">对照原文 ↗</a>{nxt}</footer></article>'''
  heights=[48+20*((len(msg)+38)//39) for _,msg in extra]
  p=pdf.new_page(width=595,height=(842 if src or reuse else 610)+sum(heights))
  def box(rect,msg,size,color='#183448',lh=1.5):
   res=p.insert_htmlbox(fitz.Rect(*rect),'<div lang="zh-Hans">'+msg+'</div>',css=f'*{{margin:0;padding:0;font-family:sans-serif;font-size:{size}pt;line-height:{lh};color:{color}}} p{{margin-bottom:7pt}}')
   if res[1]<.99:print(n,size,round(res[1],2))
   return res[0]
  box((34,18,520,41),f'人工智能系统　 /　 {name}零基础伴读　　 ·　　 '+g[6:],10,'#08756d')
  box((517,18,590,42),f'{n:02} / {len(data)}',10)
  box((34,40,569,82),html.escape(title),18)
  rect=fitz.Rect(35,80,560,375.32)
  if reuse:
   p.insert_image(rect,stream=jpeg)
  elif src:
   p.show_pdf_page(rect,src,n-1)
  else:
   rect=fitz.Rect(35,80,560,115)
   box((45,86,550,113),f'点击对照原课件第 {n} 页  /  {Path(filename).stem}',11,'#08756d')
  p.draw_rect(rect,color=(.81,.86,.87),width=.6)
  spare=box((35,392 if src or reuse else 136,560,718 if src or reuse else 475),body,14 if number!=5 else 12.4,lh=1.61)
  # Use the unused body space before increasing the PDF page height.
  reclaim=min(sum(heights),max(0,int(spare)-8))
  shift=(0 if src or reuse else 240)+reclaim
  for (label,msg),height in zip(extra,heights):
   y=720-shift
   p.draw_rect((35,y,560,y+height-6),fill=(.95,.97,.98),color=None)
   color='#943910' if label.startswith(('考试提示','范围提醒')) else '#115976'
   box((46,y+6,550,y+28),html.escape(label),11.5,color)
   box((46,y+28,550,y+height-7),html.escape(msg),12,lh=1.46)
   shift-=height
  p.draw_rect((35,724-shift,560,807-shift),fill=(.9,.96,.94),color=None)
  box((46,731-shift,550,801-shift),'自测　'+q+'<br>解答　'+a,11.2,'#07564e')
  box((35,814-shift,561,838-shift),f'原课件　Siyuan Feng  /  Shanghai Innovation Institute　　　·　　　{Path(filename).stem}　 /　 {n:02}',8.6,'#496276')
  if reclaim:
   p.set_cropbox(fitz.Rect(0,0,595,p.rect.height-reclaim))
  p.insert_link({'kind':fitz.LINK_URI,'from':rect,'uri':url+'#page='+str(n)})
 (path/(name+'-逐页伴读.html')).write_text(out.replace('OPTIONS',opts)+'''</main><script>function sync(){
 const id=location.hash.slice(1), target=document.getElementById(id);
 document.querySelector("select").value=id.split("-")[0]||"top";
 if(target && target.matches("details.lecture")){target.open=true;target.scrollIntoView()}
}onhashchange=sync;sync()</script></html>''')
 pdf.set_toc([[1,f'{n:02}  '+s.splitlines()[0],n] for n,s in enumerate(data,1)])
 pdf.save(path/(name+'-逐页讲义.pdf'),garbage=4,deflate=True)
 print('Rendered',name,len(data),flush=True)

# Build every book by default. A partial rebuild still checks the whole set.
for number,book in enumerate(sources,1):
 if args.index_only or (args.only and number not in args.only):
  continue
 render(number,*book)


# Produce the cross-book index after checking each PDF and HTML file.
p=path
intro=['从预测值 2 和目标 6 出发，跟着一次训练认识整个系统。','沿两条路径求出同一个输入的梯度，再手算注意力反向传播。','画出两块缓冲区的时间线，推导分块矩阵乘怎样复用数据。','从一个线程的地址算到四个输出格，再把八个数并行加成 25。','对照 DMA 和 ALU 的分工，理解昇腾的搬运、计算与同步。','从矩阵乘加出发，追踪编译器怎样合并循环、减少临时数组。','从一次加权平均推到长文本分块，分清历史要存多少和每步读多少。','跟踪一块注意力分数的去向，再用物理块号复原一段文字。','让四个进程合作求出 1111，比较整段转发、环与树的成本。','跟着两张卡看十六层网络，逐页数显存和流水线空闲时间。','同一对数字应该拼接还是相加？从矩阵分块推到专家路由。','从一次请求入队到生成结束，算首词延迟与缓存交接成本。','手算 INT4 存储量，沿候选树验证下一词，再为动态批次选择 CUDA 图。','从四份代码补丁算出 GRPO 优势，再追踪一次训练的排队、更新和发布。']
out='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>人工智能系统 · 逐页精读</title><style>
*{box-sizing:border-box}body{background:#f6f6f1;color:#183448;font:17px/1.7 system-ui,"PingFang SC",sans-serif;margin:0}main{max-width:940px;margin:auto;padding:5vh 5% 15vh}h1{font-size:clamp(30px,5vw,46px);line-height:1.2;letter-spacing:-1px}small,b,a{color:#067268}
input{width:100%;font:inherit;border:1px solid #78928d;border-radius:8px;padding:12px 16px}a{text-underline-offset:4px}
section{border-top:1px solid #b8c7c6;padding:18px 0}h2,p{margin:6px 0 12px}h2 a{text-decoration:none;color:inherit}
aside{background:#e2eee7;margin:25px 0;padding:16px 20px;border-radius:8px}#results a{display:block;border-bottom:1px solid #c6d0d2;padding:8px 0}summary{cursor:pointer}
details a{display:inline-block;margin-right:18px}
nav{display:flex;flex-wrap:wrap;gap:1em;align-items:center}nav a:first-child{background:#143146;color:white;padding:4px 14px;border-radius:5px;text-decoration:none}</style>
<main><small>上海创智学院　 /　 Siyuan Feng　 /　 2026</small>
<h1>人工智能系统 · 逐页精读</h1>
<p>第 01–14 讲　·　950 页逐页讲解　·　950 道自测</p>
<p>搜索「考试提示」「范围提醒」或「第1次课」定位课堂补充。点击带时间的标题展开，时间对应合并回放中的段落起点。课堂内容由自动转写整理，算例含补充说明，考试安排以最新通知为准。</p>
<input type="search" placeholder="跨讲搜索，例如 分块、Softmax、All-Reduce、ZeRO" aria-label="搜索各讲中文讲解、练习和例题" id="search">
<div id="results"></div><div id="home">
<aside><b>从一个例子开始</b><p>先在原课件上找出输入和输出，试着口述中间一步。遇到公式，把例子里的数字代进去，再展开自测。下列四条路线可以跨讲对照。</p>'''
files={i:f'{i:02}-{book[1]}-逐页伴读.html' for i,book in enumerate(sources,1)}
for title,items in [('训练与硬件',[('更新权重',1,7),('残差求导',2,17),('双缓冲',3,24),('DMA 与计算',5,6)]),('分块矩阵乘',[('定理与证明',3,30),('四格手算',4,107),('昇腾矩阵乘',5,24),('编译循环',6,20),('地址与分块',6,44),('列切与行切',11,3),('激活顺序',11,6)]),('注意力',[('手算权重',7,11),('合并证明',7,24),('局部重算',8,12),('跨卡合并',11,23)]),('多卡与推理',[('归约分发',9,23),('显存预算',10,95),('专家路由',11,40),('服务调度',12,15),('推测解码',13,35),('组内优势',14,8),('异步训练',14,42)])]:
 out+='<div>'+title+'　'+' → '.join(f'<a href="{files[i]}#p{j}">{t}</a>' for t,i,j in items)+'</div>'
out+='</aside>'
topics=['从训练到计算图','自动微分','缓存与分块','CUDA 索引','Warp 与访存','昇腾与小测讲评','流水线与编译','注意力与 KV','分块注意力与分页','集合通信与 ZeRO','流水线与张量并行','专家并行与推理指标','量化与小测讲评','推测解码与期末答疑']
assert set(sessions)==set(range(1,len(topics)+1))
exam_files=('mock-final.pdf','mock-final-solutions.pdf','mock-final-b.pdf','mock-final-b-solutions.pdf')
(p/'exams').mkdir(exist_ok=True)
for filename in exam_files:
 (p/'exams'/filename).write_bytes((root/'exams'/filename).read_bytes())
out+='<section><h2>期末模拟卷 · 每套 120 分钟</h2><p>B 卷 · 进阶　<a href="exams/mock-final-b.pdf">打开试题册 PDF</a>　·　<a href="exams/mock-final-b-solutions.pdf">打开答案册 PDF</a></p><p>A 卷 · 基础　<a href="exams/mock-final.pdf">打开试题册 PDF</a>　·　<a href="exams/mock-final-solutions.pdf">打开答案册 PDF</a></p><p>参照两次小测自拟，每套 22 题共 100 分。两册各 8 页，按页对照解题步骤、给分点和 PPT 页码。</p></section>'
out+='<section><h2><a href="final-review.html">期末复习讲义 · 按 Lecture 查考点</a></h2><p>按会考、可能考、不考筛选，附 PPT 页码、妙记时间戳和 26 道例题。先做题，再展开解法。</p></section>'
out+='<section id="replays"><h2>按上课顺序复习</h2><p>同一次课可能跨几份 PPT。展开后点击主题，直接跳到对应页的课堂讲解。时间从当次合并回放开头算起。</p>'
for lesson,topic in enumerate(topics,1):
 entries=sorted(sessions[lesson])
 out+=f'<details style="margin:8px 0"><summary>第{lesson}次课　{topic} · {len(entries)} 条</summary>'
 for stamp,kind,title,book,page,slot in entries:
  color='#943910' if kind in ('考试提示','范围提醒') else '#115976'
  out+=f'<a style="display:block;padding:5px 0;color:{color}" href="{files[book]}#p{page}-note{slot}">{stamp}　{kind}　{html.escape(title)}　·　{book:02} P{page}</a>'
 out+='</details>'
out+='</section>'
data=[];count=0
for i,h in files.items():
 filename=sources[i-1][0]
 src=fitz.open(args.cache/filename) if (args.slides or args.web) and not reuse else None
 pdf=p/h.replace('逐页伴读.html','逐页讲义.pdf');d=fitz.open(pdf)
 H=(p/h).read_text()
 assert len(d)==len(d.get_toc())==H.count('<details>')==H.count('<article')
 assert H.count('data:image/jpeg')==(len(d) if args.slides else 0)
 if args.web:
  articles=H.split('<article id="')[1:]
  for page,article in enumerate(articles,1):
   image_url=f'slides/{i:02}-{page:03}.jpg'
   assert article.startswith(f'p{page}"') and article.count('<img ')==1
   assert article.index(f'src="{image_url}"') < article.index('<p>') < article.index('<details>')
   assert fitz.Pixmap(str(p/image_url)).width >= 1360
 if src: assert len(src)==len(d)
 a=[];j=0
 for line in lines(i):
  if line.startswith('@'):
   a.append(f'<a href="{h}#p{j+1}">P{j+1} {line[1:]}</a>');continue
  j+=1;t,b,q,r=line.split('|');count+=len(line)
  assert H.count(f'id="p{j}"')==1 and H.count(f'value="p{j}"')==1
  assert b.count('/')>=1 and all(html.escape(w) in H for w in [*b.split('/'),q,r])
  assert d.get_toc()[j-1][2]==j and f'#page={j}"' in H
  z=d[j-1];assert len(z.get_links()) and z.get_links()[0]['uri'].endswith(f'#page={j}')
  norm=lambda s:re.sub(r'[^a-zA-Z0-9一-鿿]' , '',unicodedata.normalize('NFKC',s))
  page_text=norm(z.get_text())
  for x in [t,b,q,r]:
   assert norm(x) in page_text, (i,j,x[:20])

  for slot,(label,msg) in enumerate(classroom.get((i,j),[]),1):
   assert H.count(f'id="p{j}-note{slot}"')==1
   assert all(html.escape(part) in H and norm(part) in page_text for part in (label,msg)),(i,j,label)
   line+=' '+label+' '+msg
   count+=len(label)+len(msg)
  data.append([f'{i:02} · P{j}　{t}',f'{h}#p{j}',(line+' '+(src[j-1].get_text() if src else '')).lower()])
 assert j==len(d)
 print(i,j)
 out+=f'<section><small>第 {i:02} 讲　 /　{j} 页</small><h2><a href="{h}">{h.split("-")[1]}</a></h2><p>{intro[i-1]}</p><nav><a href="{h}">开始伴读</a><a href="{pdf.name}">PDF 讲义</a><a href="https://syfeng.net/assets/teaching/system-for-ai/2026/{filename}">原课件</a></nav><details><summary>按小节跳转</summary>{"".join(a)}</details></section>'
assert len(data)==950
assert set(classroom).issubset({(i,j) for i in files for j in range(1,1+sum(not l.startswith('@') for l in lines(i)))})
out+='''<p>原课件见 <a href="https://syfeng.net/pages/teaching.html">课程主页</a>。讲解与自测为补充学习材料。硬件、模型及代码版本按课件解读，示例代码没有在目标硬件上实测。</p></div></main><script>const db='''+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+''';const s=document.querySelector('#search'),r=document.querySelector('#results'),home=document.querySelector('#home');function find(){let v=s.value.trim().toLowerCase();r.replaceChildren();home.hidden=!!v;if(!v)return;let rows=db.filter(x=>v.split(/\\s+/).every(k=>x[2].includes(k)));r.textContent='匹配 '+rows.length+' 页';for(let [name,link] of rows){let a=document.createElement('a');a.textContent=name;a.href=link;r.append(a)}}s.oninput=find;window.onpageshow=find;</script></html>'''
(p/'index.html').write_text(out)
review=render_review((root/'FINAL_REVIEW.md').read_text(encoding='utf-8'))
assert review.count('<details>')==review.count('</details>')==26
(p/'final-review.html').write_text(review,encoding='utf-8')
if args.web:
 print('Validated',len(data),'illustrated pages')
 raise SystemExit(0)
zpath=p.parent/'人工智能系统01-14精读.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for f in sorted(p.iterdir()):
  if f.name in ('index.html','final-review.html') or f.name in files.values() or f.name.replace('逐页讲义.pdf','逐页伴读.html') in files.values():
   z.write(f,p.name+'/'+f.name)
 for filename in exam_files:
  z.write(p/'exams'/filename,p.name+'/exams/'+filename)
with zipfile.ZipFile(zpath) as z:
 assert len(z.namelist())==2*len(files)+2+len(exam_files) and z.testzip() is None
print('Validated',len(data),'pages,',count,'characters,',zpath.stat().st_size,'archive bytes')
