// Reads a study page from its own address and lifts off only what the new front page already shows
// (the old menu, the repeated disclaimer line, the breadcrumb). Every other word stays as written.
const HERE=/^https?:\/\/(www\.)?mf\.vipulanand\.in(?=\/|$)/;
const BY_ADDRESS=Object.fromEntries(Object.entries(WHERE).map(([s,w])=>[w.at,s]));
// a page's own styles, kept inside its own frame
const ownStyles=css=>css
 .replace(/@media \(prefers-color-scheme: ?dark\) ?\{ ?:root:not\(\[data-theme="light"\]\) ?\{([\s\S]*?)\} ?\}/g,':host([data-theme=dark]){$1}')
 .replace(/:root\[data-theme=\w+\]\{color-scheme:\w+\}/g,'')
 .replace(/\n\[data-theme="dark"\] ?\{/g,'\n:host([data-theme=dark]) {')
 .replace(/color-scheme: ?(light )?dark;?/g,'')
 .replace(/(?<![\w-]):root/g,':host').replace(/\bhtml, ?body\b/g,'.pg')
 .replace(/(^|[}\n,;{]\s*)html\s*\{/g,'$1.pg{').replace(/(^|[}\n,{]\s*)body(?=[\s{,.:])/g,'$1.pg');
async function readPage(w,slug,card){
 const res=await fetch(w.at);if(!res.ok)throw res.status;
 const doc=new DOMParser().parseFromString(await res.text(),'text/html'),q=(s,r=doc)=>[...r.querySelectorAll(s)];
 const css=q('style').map(x=>x.textContent).join('\n'),scripts=[],md=doc.querySelector('body>.markdown-body');
 const root=md||doc.body;
 if(md){const h=md.querySelector(':scope>h1:first-child>a');if(h&&new URL(h.getAttribute('href'),location.origin).pathname=='/')h.parentElement.remove();q('.footer',md).forEach(x=>x.remove());q('table',md).forEach(x=>{const d=doc.createElement('div');d.className='tbl';x.replaceWith(d);d.append(x)})}
 else q('script',root).forEach(x=>{if(!x.src&&(!x.type||/javascript/.test(x.type)))scripts.push(new Function('document',x.textContent))});
 q('script,style',root).forEach(x=>x.remove());
 if(slug!='narrative')q('header.site-header,nav.cardnav',root).forEach(x=>x.remove());
 if(!w.own){
  q('p.disclaimer,div.disclaimer,p.crumb,p.breadcrumb',root).forEach(x=>x.remove());
  q('footer',root).forEach(x=>{if(/^Research only, not investment advice\.$/.test(x.textContent.trim()))x.remove()});
  if(slug!='cover-document')q('nav.toc',root).forEach(x=>{const d=doc.createElement('details');d.className='toc';d.innerHTML='<summary>On this page</summary>';d.append(...x.childNodes);x.replaceWith(d)});
  q('button[onclick="window.print()"]',root).forEach(x=>x.remove());
  if(slug!='cover-document')q('main,div.wrap',root).forEach(x=>x.replaceWith(...x.childNodes));
 }
 const base=location.origin+w.at;
 q('a[href]',root).forEach(a=>{
  const h=a.getAttribute('href').replace(HERE,'')||'/';
  if(h[0]=='#'){if(slug!='today-card'){a.setAttribute('href','#'+slug)}else a.setAttribute('href','#today');a.dataset.at=h.slice(1);return}
  const u=new URL(h,base);if(u.origin!=location.origin){a.setAttribute('href',h);return}
  const p=u.pathname.replace(/index\.html$/,''),s=p==`/cards/${card}/`?'today':BY_ADDRESS[p]||LEADS[p];
  if(s){a.setAttribute('href','#'+s);if(u.hash)a.dataset.at=decodeURIComponent(u.hash.slice(1))}else a.setAttribute('href',u.pathname+u.search+u.hash)});
 q('img[src]',root).forEach(i=>{const s=i.getAttribute('src');if(!s.startsWith('data:'))i.setAttribute('src',new URL(s.replace(HERE,''),base).pathname);i.setAttribute('loading','lazy')});
 return{mode:w.own?'shadow':'light',address:w.at,css:w.own?ownStyles(css):'',html:root.innerHTML,scripts};
}
