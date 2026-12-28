"""Render the constrained headings, numbered solutions and diagrams in FINAL_REVIEW.md."""
from html import escape
import re

PAGE = """<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>人工智能系统 · 期末复习讲义</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f7f7f2;color:#183448;font:17px/1.85 system-ui,"PingFang SC",sans-serif}
main,nav{max-width:900px;margin:auto;padding:0 5%}main{padding-bottom:15vh}
header{background:#143146;color:white;padding:12px 0}nav{display:flex;align-items:center;gap:14px}
nav a{color:white;margin-right:auto}a{color:#086c65;text-underline-offset:4px}button,select{font:inherit;color:inherit;border:1px solid #a2b9b6;border-radius:6px;background:white;padding:4px 10px;cursor:pointer}
h1,h2,h3{line-height:1.45}h1{font-size:clamp(28px,5vw,43px);margin:1.15em 0 .4em}h2{margin:2em 0 .75em}h3{font-size:1.13em;margin:0 0 .75em}
p,ol{margin:.7em 0}ol{padding-left:1.6em}li{margin:.45em 0}
.controls{display:flex;flex-wrap:wrap;gap:8px;padding:12px 0;border-block:1px solid #bed0cc}
.controls select{max-width:100%}#jump{flex:1;min-width:160px}
article{padding:20px 24px;background:white;border-radius:10px;border:1px solid #d9e3de;margin-bottom:16px}
.tag{font-size:.82em;padding:4px 9px;margin-right:10px;border-radius:5px;color:#335469;background:#e7eff6;display:inline-block}
[data-kind="会考"] .tag{color:#8a330e;background:#ffead8}
[data-kind="可能考"] .tag{color:#805904;background:#fff3c5}
[data-kind="不考"] .tag{color:#14574f;background:#d9f1e9}
.ref{font-size:.88em;color:#496276;overflow-wrap:anywhere}
details{background:#eff6f3;border-radius:8px;margin:12px 0;padding:9px 16px}
summary{cursor:pointer;color:#07564e;font-weight:650}
pre{overflow-x:auto;font:15px/1.6 monospace}section{scroll-margin-top:18px}
.back{font-size:.88em;float:right;margin-top:5px}
@media(max-width:600px){article{padding:16px}body{font-size:16px}h2{font-size:1.2em}details{padding:8px 11px}}
@media print{header,.controls,.back,summary{display:none}body{font-size:11pt;background:white}main{padding:0}article,details{border:none;background:white;padding:0}h2,h3,.ref{break-after:avoid}li,pre{break-inside:avoid}pre{font-size:9pt}}
</style><header><nav><a href="index.html">← 全册目录</a><span>2026 秋季 · 期末复习</span></nav></header><main id="top">"""

SCRIPT = """</main><script>
const sections=[...document.querySelectorAll("section")],filter=document.querySelector("#kind"),jump=document.querySelector("#jump");
function apply(){
 for(const section of sections){
  for(const a of section.querySelectorAll("article"))a.hidden=!!filter.value && a.dataset.kind!==filter.value;
  section.hidden=!section.querySelector("article:not([hidden])");
  jump.querySelector('[value="'+section.id+'"]').disabled=section.hidden;
 }
 jump.value="";
}
filter.onchange=apply;
jump.onchange=()=>{if(jump.value)location.hash=jump.value};
function expand(state){for(const note of document.querySelectorAll("details"))note.open=state}
const toggle=document.querySelector("#toggle");
toggle.onclick=()=>{const open=!!document.querySelector("details:not([open])");expand(open);toggle.textContent=open?"收起解法":"展开解法"};
let closed;
window.onbeforeprint=()=>{closed=[...document.querySelectorAll("details:not([open])")];expand(true)};
window.onafterprint=()=>{for(const item of closed||[])item.open=false};
</script></html>"""


def inline(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', escape(text))
    return re.sub(r'\[([^]]+)\]\((https://syfeng\.net/[^)]+)\)', r'<a href="\2">\1</a>', text)


def render_review(markdown):
    titles = re.findall(r'^## (Lecture \d+ .+)$', markdown, re.M)
    assert len(titles) == 14
    kinds = ['会考', '可能考', '不考', '课堂练习', '范围说明']
    controls = ('<div class="controls"><select id="kind" aria-label="筛选范围"><option value="">全部范围</option>'
                + ''.join(f'<option>{k}</option>' for k in kinds)
                + '</select><select id="jump" aria-label="跳到讲次"><option value="">跳到 Lecture…</option>'
                + ''.join(f'<option value="L{i:02}">{escape(t)}</option>' for i,t in enumerate(titles,1))
                + '</select><button id="toggle">展开解法</button></div>')
    output = [PAGE]
    for i, chapter in enumerate(markdown.split('\n## ')):
        if not i:
            title, *intro = chapter.strip().split('\n\n')
            output.append(f'<h1>{inline(title[2:])}</h1>')
            output.extend(f'<p>{inline(p)}</p>' for p in intro)
            output.append(controls)
            continue
        title, *parts = chapter.split('\n### ')
        assert title.strip() == titles[i-1] and parts
        output.append(f'<section id="L{i:02}"><a class="back" href="#top">回到顶部</a><h2>{escape(title.strip())}</h2>')
        for part in parts:
            heading, body = part.split('\n',1)
            kind,topic = heading.split('｜',1)
            assert kind in kinds
            output.append(f'<article data-kind="{kind}"><h3><span class="tag">{kind}</span>{escape(topic)}</h3>')
            solution = False
            for block in body.strip().split('\n\n'):
                if block.startswith('**例 '):
                    if solution:
                        output.append('</details>')
                    output.append(f'<p>{inline(block)}</p><details><summary>查看详细解法</summary>')
                    solution = True
                elif block.startswith('```'):
                    output.append('<pre>'+escape(block.split('\n',1)[1].removesuffix('```'))+'</pre>')
                elif re.match(r'^\d+\. ',block):
                    steps = [line.split('. ',1) for line in block.splitlines()]
                    output.append(f'<ol start="{int(steps[0][0])}">'+''.join(f'<li>{inline(s)}</li>' for _,s in steps)+'</ol>')
                else:
                    cls = 'ref' if block.startswith('[PPT') else 'text'
                    output.append(f'<p class="{cls}">{inline(block)}</p>')
            if solution:
                output.append('</details>')
            output.append('</article>')
        output.append('</section>')
    return '\n'.join(output)+SCRIPT
