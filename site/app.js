import { marked } from './vendor/marked.esm.js';

const $ = id => document.getElementById(id);
const ROOT = new URL('../', import.meta.url);
const REPO = 'https://github.com/thejacobbennett/enterprise-analytics-playbook/blob/main/';
let manifest, docs, current, token = 0, tocObserver, searchRun = 0, indexing, zoom = 1;
const cache = new Map(), plain = new Map();
const groupOpen = new Map();
const el = (tag, cls, text) => {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  if (text != null) node.textContent = text;
  return node;
};
const link = (path, text, cls, anchor) => {
  const a = el('a', cls, text);
  a.href = routeURL(path, anchor);
  a.dataset.doc = path;
  if (anchor) a.dataset.anchor = anchor;
  return a;
};
function routeURL(path, anchor='') {
  const q = path === 'README.md' ? '?' : '?doc=' + encodeURIComponent(path);
  return q + (anchor ? '#' + encodeURIComponent(anchor) : '');
}
function pathFromURL(url) {
  if (url.origin !== ROOT.origin || !url.pathname.startsWith(ROOT.pathname)) return null;
  try {return decodeURIComponent(url.pathname.slice(ROOT.pathname.length));} catch {return null;}
}
function fileURL(path) { return new URL(path, ROOT).href; }
function groupTitle(id) {return manifest.groups.find(g=>g.id===id)?.title || 'Overview';}
function groupDocs(id) {return manifest.documents.filter(d=>d.group===id);}
function headingSlug(str) {return str.toLowerCase().trim().replace(/[^\p{L}\p{N}\s_-]/gu,'').replace(/\s+/g,'-');}
function closeNav() {$('sidebar').classList.remove('mobile-open'); $('mobile-shade').hidden = true; $('menu').setAttribute('aria-expanded','false');}
function openNav() {document.body.classList.remove('reader'); $('reading').setAttribute('aria-pressed','false');$('sidebar').classList.add('mobile-open');$('mobile-shade').hidden=false;$('menu').setAttribute('aria-expanded','true');}
$('menu').addEventListener('click',()=> $('sidebar').classList.contains('mobile-open')?closeNav():openNav());
$('mobile-shade').addEventListener('click',closeNav);
$('reading').addEventListener('click',()=>{
  closeNav(); const on=document.body.classList.toggle('reader');
  $('reading').setAttribute('aria-pressed',String(on));
});
$('fullscreen').addEventListener('click', async () => {
  if(document.fullscreenElement){await document.exitFullscreen?.();return;}
  try {if(document.documentElement.requestFullscreen){await document.documentElement.requestFullscreen();return;}}catch{}
  closeNav();document.body.classList.toggle('reader');$('reading').setAttribute('aria-pressed',String(document.body.classList.contains('reader')));
});
document.addEventListener('fullscreenchange', () => {
  const active=Boolean(document.fullscreenElement);$('fullscreen').title=active?'Exit full screen':'Full screen';$('fullscreen').setAttribute('aria-label',$('fullscreen').title);
  if(active){closeNav();document.body.classList.add('reader');$('reading').setAttribute('aria-pressed','true');}
});
try{document.documentElement.dataset.theme=localStorage.getItem('playbook-theme') || (matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');}catch{}
$('theme').addEventListener('click',()=>{
  const theme=document.documentElement.dataset.theme==='dark'?'light':'dark';
  document.documentElement.dataset.theme=theme;try{localStorage.setItem('playbook-theme',theme);}catch{}
});
function nav(){
  const container=$('nav');container.replaceChildren();
  const home=link('README.md','Overview','nav-link nav-home');
  if(current?.path==='README.md')home.setAttribute('aria-current','page');container.append(home);
  for(const group of manifest.groups){
    const block=el('div','group'), button=el('button','group-toggle'), icon=document.createElementNS('http://www.w3.org/2000/svg','svg');
    icon.setAttribute('viewBox','0 0 24 24');icon.setAttribute('aria-hidden','true'); const p=document.createElementNS(icon.namespaceURI,'path');p.setAttribute('d','m9 5 7 7-7 7');icon.append(p);
    const expanded=groupOpen.has(group.id)?groupOpen.get(group.id): current?.group===group.id;
    button.append(icon,el('span','',group.title));button.setAttribute('aria-expanded',String(expanded));button.setAttribute('aria-controls','nav-'+group.id);
    const list=el('div','nav-list');list.id='nav-'+group.id;list.hidden=!expanded;
    for(const d of groupDocs(group.id)){
      let title=d.path===group.id+'/README.md'?'Section overview':d.title;
      const a=link(d.path,title,'nav-link');if(current?.path===d.path)a.setAttribute('aria-current','page');list.append(a);
    }
    button.addEventListener('click',()=>{list.hidden=!list.hidden;groupOpen.set(group.id,!list.hidden);button.setAttribute('aria-expanded',String(!list.hidden));});
    block.append(button,list);container.append(block);
  }
}
async function read(path){
  if(cache.has(path))return cache.get(path);
  const promise=fetch(fileURL(path),{cache:'no-cache'}).then(r=>{if(!r.ok)throw Error('Could not load '+path);return r.text();});
  cache.set(path,promise);
  try{return await promise;}catch(e){cache.delete(path);throw e;}
}
// Markdown is maintained in the repository. Remove executable markup and unsafe attributes.
const allowed=new Set('A ABBR B BLOCKQUOTE BR CODE DEL DIV EM H1 H2 H3 H4 H5 H6 HR I IMG INPUT KBD LI OL P PRE S SMALL SPAN STRONG SUB SUP TABLE TBODY TD TH THEAD TR UL'.split(' '));
function safeMarkdown(source){
  const parser=new DOMParser();const temp=parser.parseFromString(marked.parse(source,{gfm:true,breaks:false}),'text/html');
  for(const node of [...temp.body.querySelectorAll('*')]){
    if(!allowed.has(node.tagName)){if(['SCRIPT','STYLE','IFRAME','OBJECT','EMBED','FORM','SVG','MATH'].includes(node.tagName))node.remove();else node.replaceWith(...node.childNodes);continue;}
    for(const attr of [...node.attributes]){
      const permitted=['href','src','title','alt','class','id','start','type','disabled','checked','align'].includes(attr.name);
      if(!permitted||(/^on/i.test(attr.name)))node.removeAttribute(attr.name);
      else if(['href','src'].includes(attr.name)&&/^(?:\s*javascript:|\s*data:|\s*vbscript:)/i.test(attr.value))node.removeAttribute(attr.name);
    }
    if(node.tagName==='INPUT'){node.type='checkbox';node.disabled=true;}
  }
  const frag=document.createDocumentFragment();frag.append(...temp.body.childNodes);return frag;
}
function resolveLinks(container,doc){
  for(const a of container.querySelectorAll('a[href]')){
    const href=a.getAttribute('href');
    if(href.startsWith('#')){a.href=routeURL(doc.path,safeDecode(href.slice(1)));a.dataset.doc=doc.path;a.dataset.anchor=safeDecode(href.slice(1));continue;}
    let url;try{url=new URL(href,fileURL(doc.path));}catch{a.removeAttribute('href');continue;}
    const path=pathFromURL(url);
    if(path&&docs.has(path)){
      a.href=routeURL(path,safeDecode(url.hash.slice(1)));a.dataset.doc=path;a.dataset.anchor=safeDecode(url.hash.slice(1));
    }else if(path&&/\.(svg|png|jpeg|jpg|webp)$/i.test(path)){
      a.href=url.href;a.dataset.image=url.href;
    }else if(path){
      a.href=REPO+path.split('/').map(encodeURIComponent).join('/')+url.hash;
      a.target='_blank';a.rel='noopener noreferrer';
    }else if(['http:','https:','mailto:'].includes(url.protocol)){
      a.href=url.href;if(url.protocol!=='mailto:'){a.target='_blank';a.rel='noopener noreferrer';}
    }else a.removeAttribute('href');
  }
  for(const img of [...container.querySelectorAll('img[src]')]){
    const raw=img.getAttribute('src');let url;try{url=new URL(raw,fileURL(doc.path));}catch{img.remove();continue;}
    if(!['http:','https:'].includes(url.protocol)){img.remove();continue;}
    const button=figure(url.href,img.alt || 'Illustration');img.replaceWith(button);
    if(button.parentElement?.tagName==='P' && button.parentElement.childNodes.length===1)button.parentElement.replaceWith(button);
  }
}
function safeDecode(str){try{return decodeURIComponent(str);}catch{return str;}}
function figure(src,label){
  const button=el('button','media');button.type='button';button.dataset.image=src;button.dataset.title=label;button.setAttribute('aria-label','Expand '+label);
  const img=el('img');img.src=src;img.alt=label;img.loading='lazy';const cap=el('span','expand-label','↗  Expand diagram');button.append(img,cap);return button;
}
function format(container,doc){
  const signature = container.querySelector('h1 + p');
  if(signature?.textContent.includes('Jacob Bennett · Bulldog Analytics · Enterprise Analytics Playbook'))signature.classList.add('chapter-byline');
  const seen=new Map();for(const h of container.querySelectorAll('h1,h2,h3,h4,h5,h6')){
    const slug=headingSlug(h.textContent);const n=seen.get(slug)||0;seen.set(slug,n+1);h.id=slug+(n?'-'+n:'');
  }
  for(const table of [...container.querySelectorAll('table')]){const wrapper=el('div','table-wrap');wrapper.tabIndex=0;wrapper.setAttribute('role','region');wrapper.setAttribute('aria-label','Scrollable table');table.replaceWith(wrapper);wrapper.append(table);}
  for(const pre of [...container.querySelectorAll('pre')]){
    const code=pre.querySelector('code');if(!code)continue;
    if(code.classList.contains('language-mermaid')){
      const diagram=doc.diagrams.find(d=>d.source.trim()===code.textContent.trim());
      if(diagram){pre.replaceWith(figure(fileURL(diagram.file),'Workflow diagram'));continue;}
      const note=el('p','status','This workflow has changed since the last diagram build. The editable diagram source appears below.');pre.before(note);
    }
    const shell=el('div','code-shell');const button=el('button','copy-code','Copy');button.type='button';
    button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(code.textContent);button.textContent='Copied';}catch{button.textContent='Select code';}setTimeout(()=>button.textContent='Copy',1400);});
    pre.replaceWith(shell);shell.append(button,pre);
  }
}
function home(){
  const content=$('content');content.replaceChildren();
  const hero=el('section','home-intro');hero.append(el('div','byline','Jacob Bennett · Bulldog Analytics'),el('h1','','Enterprise Analytics Playbook'),el('p','lead','Enterprise strategy, architecture, engineering standards and reusable technical patterns for trusted analytics, qualified business autonomy and governed AI.'));
  const actions=el('div','home-actions');actions.append(link('strategy/analytics-philosophy.md','Start reading →','primary-action'));
  const s=el('button','secondary-action','Search the library');s.addEventListener('click',showSearch);actions.append(s);hero.append(actions);hero.append(figure(fileURL('visuals/playbook-overview.svg'),'Enterprise analytics: from data to decisions'));content.append(hero);
  const h=el('h2','','Explore the playbook');h.id='explore-the-playbook';content.append(h);const cards=el('div','section-cards');
  for(const group of manifest.groups){
    let ds=groupDocs(group.id);if(!ds.length)continue;const card=link(ds[0].path,'','section-card'), title=el('span','card-title');title.append(el('span','',group.title),el('span','','→'));card.append(title,el('p','',group.description),el('small','',ds.length+' '+(ds.length===1?'document':'documents')));cards.append(card);
  }
  content.append(cards,el('p','home-note','Independent professional reference. All examples use synthetic or generic scenarios. Technical examples identify where validation is still required.'));$('page-nav').replaceChildren();$('toc').hidden=true;
}
function breadcrumbs(doc){
  const box=$('breadcrumb');box.replaceChildren();if(doc.path==='README.md'){box.append(el('span','','Playbook overview'));return;}
  box.append(link('README.md','Overview'),el('span','','/'));
  const gd=groupDocs(doc.group);if(gd[0]?.path!==doc.path){box.append(link(gd[0].path,groupTitle(doc.group)),el('span','','/'));}
  box.append(el('span','',doc.title));
}
function adjacent(doc){
  const box=$('page-nav');box.replaceChildren();const i=manifest.documents.findIndex(d=>d.path===doc.path);
  for(const [idx,label] of [[i-1,'← Previous'],[i+1,'Next →']]){
    const d=manifest.documents[idx];if(d){const a=link(d.path,'');a.append(el('small','',label),el('span','',d.title));box.append(a);}else box.append(el('span'));
  }
  let source=el('div','chapter-source'), a=el('a','','View source on GitHub ↗');a.href=REPO+doc.path;a.target='_blank';a.rel='noopener noreferrer';source.append(a);$('content').append(source);
}
function setupToc(doc){
  if(tocObserver)tocObserver.disconnect();const list=$('toc-links');list.replaceChildren();
  const headings=[...$('content').querySelectorAll('h2,h3,h4')];$('toc').hidden=!headings.length;
  for(const h of headings){const a=link(doc.path,h.textContent,'level-'+h.tagName.slice(1),h.id);list.append(a);}
  if(headings.length){
    const active=()=>{let h=headings[0];for(const v of headings)if(v.getBoundingClientRect().top<=115)h=v;for(const a of list.children)a.classList.toggle('active',a.dataset.anchor===h.id);};
    tocObserver=new IntersectionObserver(active,{rootMargin:'-85px 0px -70% 0px'});headings.forEach(h=>tocObserver.observe(h));active();
  }
}
async function render(path, anchor='', push=false){
  if(!docs.has(path)){path='README.md';anchor='';}
  if(push){history.pushState(null,'',routeURL(path,anchor));}
  closeNav();
  if(current?.path===path&&anchor){scrollToAnchor(anchor);return;}
  const id=++token;current=docs.get(path);groupOpen.set(current.group,true);nav();breadcrumbs(current);document.title=(path==='README.md'?'Enterprise Analytics Playbook':current.title+' · Enterprise Analytics Playbook')+' · Jacob Bennett | Bulldog Analytics';
  $('toc').hidden=true;$('page-nav').replaceChildren();window.scrollTo(0,0);
  if(path==='README.md'){home();if(anchor)scrollToAnchor(anchor);return;}
  $('content').replaceChildren(el('p','status','Loading chapter…'));
  try{
    const source=await read(path);if(id!==token)return;
    const content=$('content');content.replaceChildren(safeMarkdown(source));resolveLinks(content,current);format(content,current);setupToc(current);adjacent(current);
    if(anchor)scrollToAnchor(anchor);
  }catch(e){if(id!==token)return;const fallback=el('a','','Read this chapter on GitHub');fallback.href=REPO+path;fallback.target='_blank';fallback.rel='noopener';$('content').replaceChildren(el('p','status','This chapter could not be loaded.'),fallback);}
}
function scrollToAnchor(anchor){
  const target=document.getElementById(anchor);if(target)target.scrollIntoView({block:'start'});else window.scrollTo(0,0);
}
function fromLocation(){const params=new URLSearchParams(location.search);return render(params.get('doc')||'README.md',safeDecode(location.hash.slice(1)),false);}
document.addEventListener('click',event=>{
  const target=event.target.closest('[data-doc],[data-image]');
  if(!target||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey||event.button!==0)return;
  if(target.dataset.doc){event.preventDefault();render(target.dataset.doc,target.dataset.anchor||'',true);}
  else if(target.dataset.image){event.preventDefault();openDiagram(target.dataset.image,target.dataset.title||target.textContent||'Diagram');}
});
window.addEventListener('popstate',fromLocation);
const strip=s=>s.replace(/!\[[^\]]*\]\([^)]+\)/g,' ').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/[#*_`|]/g,' ').replace(/\s+/g,' ').trim();
async function indexContent(){
  if(indexing)return indexing;
  indexing=(async()=>{const files=manifest.documents;for(let i=0;i<files.length;i+=8){
    await Promise.all(files.slice(i,i+8).map(async d=>{try{plain.set(d.path,strip(await read(d.path)));}catch{}}));if($('search-dialog').open)runSearch(false);
  }})();return indexing;
}
function showSearch(){
  if(!$('search-dialog').open)$('search-dialog').showModal();$('query').focus();if(manifest)indexContent();runSearch(false);
}
$('search-open').addEventListener('click',showSearch);$('search-close').addEventListener('click',()=>$('search-dialog').close());
$('query').addEventListener('input',()=>runSearch(true));
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();showSearch();}});
function runSearch(focus=true){
  if(!manifest)return;const q=$('query').value.trim().toLowerCase();const out=$('results');out.replaceChildren();const state=$('search-status');
  if(!q){state.textContent='Search chapter titles, descriptions and full text.';return;}
  const terms=q.split(/\s+/).filter(Boolean);const ranked=[];
  for(const d of manifest.documents){
    const title=d.title.toLowerCase(), source=plain.get(d.path)||'', lower=source.toLowerCase(), group=groupTitle(d.group).toLowerCase();
    if(!terms.every(v=>title.includes(v)||lower.includes(v)||group.includes(v)))continue;
    const score=(title.includes(q)?100:0)+terms.reduce((s,v)=>s+(title.includes(v)?15:0)+(lower.includes(v)?3:0)+(group.includes(v)?4:0),0)+(lower.includes(q)?8:0);
    let start=lower.indexOf(q);if(start<0)start=lower.indexOf(terms[0]);let snippet=source?source.slice(Math.max(0,start-55),Math.max(0,start-55)+160):groupTitle(d.group);
    ranked.push({d,score,snippet});
  }
  ranked.sort((a,b)=>b.score-a.score||a.d.title.localeCompare(b.d.title));
  state.textContent=ranked.length?ranked.length+' matching chapters'+(plain.size<manifest.documents.length?' · Indexing full text…':''):plain.size<manifest.documents.length?'Searching full text…':'No matching chapters.';
  for(const {d,snippet} of ranked.slice(0,30)){
    const b=el('button','result');b.append(el('small','',groupTitle(d.group)),el('strong','',d.title),el('span','',snippet));b.addEventListener('click',()=>{$('search-dialog').close();render(d.path,'',true);});out.append(b);
  }
}
function applyZoom(){
  const stage=$('diagram-stage'),image=$('diagram-image');stage.classList.toggle('zoomed',zoom>1);image.style.width=zoom>1?zoom*100+'%':'100%';image.style.maxWidth=zoom>1?'none':'100%';
}
function openDiagram(src,title){
  $('diagram-title').textContent=title;$('diagram-image').src=src;$('diagram-image').alt=title;$('diagram-link').href=src;zoom=1;applyZoom();$('diagram-dialog').showModal();$('diagram-stage').scrollTo(0,0);
}
$('diagram-close').addEventListener('click',()=>$('diagram-dialog').close());$('zoom-in').addEventListener('click',()=>{zoom=Math.min(4,zoom+.5);applyZoom();});$('zoom-out').addEventListener('click',()=>{zoom=Math.max(1,zoom-.5);applyZoom();});$('zoom-reset').addEventListener('click',()=>{zoom=1;applyZoom();$('diagram-stage').scrollTo(0,0);});
for(const id of ['search-dialog','diagram-dialog'])$(id).addEventListener('click',e=>{if(e.target===$(id))$(id).close();});
(async()=>{try{const r=await fetch(new URL('manifest.json',import.meta.url),{cache:'no-cache'});if(!r.ok)throw Error('Manifest unavailable');manifest=await r.json();docs=new Map(manifest.documents.map(d=>[d.path,d]));await fromLocation();}catch(e){$('content').replaceChildren(el('p','status','The playbook could not be loaded. '));const a=el('a','','Read on GitHub');a.href='https://github.com/thejacobbennett/enterprise-analytics-playbook';$('content').append(a);console.error(e);}})();
