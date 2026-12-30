"use strict";

const $=id=>document.getElementById(id);
const project="https://github.com/taorobotics/svg-picker";
const enc=new TextEncoder(),dec=new TextDecoder(),pick=new Set(),ns="http://www.w3.org/2000/svg";
const names={thesvg:"theSVG",lucide:"Lucide",simple:"Simple Icons",lobe:"Lobe Icons",arc:"Arcticons",svg:"SVGLOGO",nv:"NVicons",pay:"Payment CN"};
const variantKeys={mono:"mono",light:"lightVariant",dark:"darkVariant",wordmark:"wordmark",outline:"outline",silhouette:"silhouette",original:"original",color:"color"};
const variants={default:""};
const shapes={
 image:"M5 3h14q2 0 2 2v14q0 2-2 2H5q-2 0-2-2V5q0-2 2-2ZM3 17l5-5 4 4 5-6 4 5M10 8a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0",
 terminal:"m4 5 7 7-7 7m10-1h7",
 globe:"M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM2 12h20M12 2c-5.5 5.5-5.5 14.5 0 20M12 2c5.5 5.5 5.5 14.5 0 20",
 credit:"M4 5h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2ZM2 10h20M6 15h4",
 code:"M7 7l-5 5 5 5M17 7l5 5-5 5M14 4l-4 16",
 next:"m9 5 7 7-7 7",
 branch:"M6 3v13M9 19a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM21 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM18 8c0 7-12 2-12 8",
 book:"M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14",
 link:"M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7",
 search:"M19.5 10.5a8 8 0 1 1-16 0 8 8 0 1 1 16 0ZM17.3 16.3 22 21",
 grid:"M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
 list:"M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5",
 download:"M12 3v12m-5-5 5 5 5-5M4 15v4q0 2 2 2h12q2 0 2-2v-4",
 moon:"M21 13.4A9 9 0 0 1 10.6 3a9.2 9.2 0 1 0 10.4 10.4Z",
 sun:"M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4",
 stack:"m12 3 10 5-10 5L2 8zM2 12l10 5 10-5M2 16l10 5 10-5",
 help:"M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM9.3 9a2.7 2.7 0 1 1 4 2.3Q12 12 12 14m0 3h.01",
 expand:"M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6",
 down:"m6 9 6 6 6-6",copy:"M10 9h9a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2ZM15 5V4q0-1-2-1H5Q3 3 3 5v9q0 2 2 2",
 check:"m4 12 5 5L20 6",x:"M6 6l12 12M6 18 18 6",
 file:"M5 3h10l4 4v14H5zM14 3v5h5M9 12h6m-6 4h6"
};
function icon(key){
 const svg=document.createElementNS(ns,"svg"),path=document.createElementNS(ns,"path");
 svg.setAttribute("viewBox","0 0 24 24");svg.setAttribute("aria-hidden","true");svg.setAttribute("class","ico");
 path.setAttribute("d",shapes[key]);svg.append(path);return svg;
}
for(const el of document.querySelectorAll("[data-icon]"))el.prepend(icon(el.dataset.icon));
const node=(tag,text,cl)=>{const el=document.createElement(tag);if(text)el.textContent=text;if(cl)el.className=cl;return el};
function tool(id,title,action){
 const btn=node("button","","tool");btn.title=title;btn.setAttribute("aria-label",title);
 btn.append(icon(id));btn.onclick=action;return btn;
}
let previousView=null,customBackground=false;
let current="all",selectedOnly=false,visible=[],timer,isList=false,opened=-1;
const PAGE_SIZE=48;
let page=1,provider="all",matches=[],revision=0,loading=false;
const chunks=new Map();
const norm=s=>s.normalize("NFKC").toLowerCase().replace(/[\s_.-]+/g,"");
const featuredCount=icons.length;
const allIds=icons.map((_,i)=>i),index=[];
const domesticSources=new Set(["svg","nv","arc","pay"]);
const localTitles={
 wechat:"微信",xiaohongshu:"小红书",taobao:"淘宝",meituan:"美团","dazhong-dianping":"大众点评",
 bilibili:"哔哩哔哩","sina-weibo":"新浪微博",baidu:"百度","netease-cloud-music":"网易云音乐",
 zhihu:"知乎",kuaishou:"快手",doubao:"豆包",huawei:"华为",xiaomi:"小米",tencent:"腾讯",
 alibaba:"阿里巴巴",jinritoutiao:"今日头条",kling:"可灵",coze:"扣子",juejin:"掘金",qzone:"QQ 空间",
 "air-china":"中国国际航空","china-railway":"中国铁路","china-eastern-airlines":"中国东方航空",
 "china-southern-airlines":"中国南方航空","cathay-pacific":"国泰航空","alibaba-cloud":"阿里云",
 "beijing-subway":"北京地铁","guangzhou-metro":"广州地铁","shenzhen-metro":"深圳地铁","shanghai-metro":"上海地铁"
};
const localBrands=new Set("air-china china-eastern-airlines china-southern-airlines china-railway cathay-pacific beijing-subway shenzhen-metro guangzhou-metro shanghai-metro csdn juejin qzone coding-badge deepin harmonyos mihoyo v2ex foxconn zte apifox tidb milvus sensenova skywork fastgpt cherrystudio cogvideo cogview higress qoder zilliz wechat xiaohongshu doubao jinritoutiao deepseek qwen bilibili baidu taobao huawei xiaomi zhihu sina-weibo kuaishou meituan netease-cloud-music tencent alibaba kimi kling coze alibaba-cloud alibabadotcom aliexpress ant-design antgroup afdian ai360 baai baichuan baiducloud bilibiliindex bocha bytedance chatglm dazhong-dianping dji gitee giteeai hailuo honor huaweicloud iflytekcloud insta360 internlm lenovo meizu minimax mixue moonshot oneplus oppo qiniu siyuan sogou tencentcloud tiangong vivo volcengine xiaomimimo zai zhipu codegeex zeroone wegame".split(" "));
const aiBrands=new Set(("openai claude gemini deepseek doubao yuanbao qwen jimeng hunyuan wenxin bailian spark stepfun modelscope siliconcloud qingyan codebuddy trae vidu longcat coze cursor windsurf openrouter n8n hugging-face model-context-protocol").split(" "));
const localOrder=new Map("wechat alipay douyin xiaohongshu taobao jd-com tmall pinduoduo xianyu meituan ele-me dazhong-dianping bilibili sina-weibo qq wechatpay wechat-miniprogram gongzhonghao shipinghao wecom dingding feishu tencent-meeting kingsoft-wps-office baidu baidu-map autonavi didi-greater-china railway-12306 ctrip-travel qunar sf-express cainiao-wireless unionpay unionpay-app tencent-video iqiyi youku tencent-qq-music netease-cloud-music douban zhihu kuaishou deepseek doubao qwen kimi kling".split(" ").map((slug,i)=>[slug,i]));
const filters={
 all:["all",()=>true],
 brands:["brands",r=>r.library!=="lucide"],
 cn:["china",r=>r.library==="cn"||domesticSources.has(r.library)||localBrands.has(r.slug)],
 ai:["ai",r=>aiBrands.has(r.slug)||r.keywords?.includes("AI")],
 lucide:["ui",r=>r.library==="lucide"]
};
// Reference the catalog so collections always use its original files and credits.
const collections={
 assist:"thesvg:openai thesvg:claude thesvg:gemini thesvg:deepseek thesvg:doubao cn:qwen lobe:kimi cn:yuanbao".split(" "),
 creative:"thesvg:figma lobe:adobe cn:jimeng lobe:midjourney lobe:kling cn:vidu thesvg:suno cn:tdesign".split(" "),
 developer:"thesvg:github thesvg:cursor thesvg:react thesvg:python lobe:codex lobe:claudecode cn:trae thesvg:typescript".split(" "),
 social:"thesvg:wechat thesvg:instagram thesvg:youtube thesvg:discord thesvg:xiaohongshu cn:douyin thesvg:bilibili thesvg:telegram".split(" "),
 office:"thesvg:notion thesvg:microsoft thesvg:gmail thesvg:google-drive cn:wecom cn:tencent-meeting cn:tapd cn:iwiki".split(" "),
 ecommerce:"thesvg:stripe thesvg:paypal thesvg:mastercard cn:alipay thesvg:visa cn:wechatpay thesvg:taobao thesvg:shopify".split(" "),
};
let collection="";
const collectionIds=new Map();
const wide=matchMedia("(min-width: 1780px)");
const shortcuts=document.querySelectorAll(".shortcuts button");
function expandPanel(active){
 for(const button of shortcuts){
  const open=button===active;
  $(button.getAttribute("aria-controls")).classList.toggle("expanded",open);
  button.setAttribute("aria-expanded",String(open));
 }
 if(!$("collections").childElementCount)buildCollections();
}
for(const button of shortcuts){
 button.onclick=()=>expandPanel(button.getAttribute("aria-expanded")==="true"?null:button);
}
wide.addEventListener("change",()=>expandPanel(null));
function buildCollections(){
 if(!wide.matches&&!$("collectionsPanel").classList.contains("expanded")&&!collectionIds.size)return;
 const ids=new Map(allIds.map(i=>[icons[i].library+":"+icons[i].slug,i]));
 const fragment=document.createDocumentFragment();
 for(const [key,keys] of Object.entries(collections)){
  const items=keys.map(k=>ids.get(k)).filter(i=>i!==undefined);
  if(!items.length)continue;
  collectionIds.set(key,items);
  const button=node("button"),logos=node("span","","samples"),label=node("strong",t(key));
  button.type="button";button.dataset.group=key;label.dataset.text=key;
  logos.setAttribute("aria-hidden","true");
  for(const i of items.slice(0,5)){
   const r=icons[i],sample=node("span");
   sample.style.backgroundColor=r.backing?.[""]||"#fff";
   logos.append(sample);
   hydrate(r).then(()=>{
    const img=artImage(i);img.alt="";sample.append(img);
   }).catch(()=>sample.remove());
  }
  button.append(label,node("small",String(items.length)),logos,icon("next"));
  button.onclick=()=>chooseCollection(collection===key?"":key);
  tab(button,collection===key);
  fragment.append(button);
 }
 $("collections").replaceChildren(fragment);
}
function chooseCollection(key){
 if(!wide.matches)expandPanel(null);
 collection=key;
 selectedOnly=false;
 current=provider=$("provider").value="all";
 $("find").value="";
 updateCategory();
 resetPage();
 const bar=document.querySelector(".bar");
 if(bar.getBoundingClientRect().top<0)bar.scrollIntoView({block:"start"});
 if(!wide.matches&&key)$("leaveCollection").focus({preventScroll:true});
}
$("leaveCollection").onclick=()=>chooseCollection("");

function buildExamples(){
 for(const [id,shape] of [["kit","stack"],["png","image"],["ico","globe"],["jsx","code"],["wall","grid"]]){
  const button=node("button"),title=node("strong",t(id+"Title")),example=node("span",t(id+"Example"));
  const action=icon("copy");
  button.type="button";
  title.dataset.text=id+"Title";
  example.dataset.text=id+"Example";
  button.dataset.hint="copyExample";
  const command=node("span",t("copyExample"),"visually-hidden");
  command.dataset.text="copyExample";
  button.append(command,icon(shape),title,action,example);
  let feedback;
  button.onclick=async()=>{
   if(!await copyText(example.textContent,"copyExample","manualInstall"))return;
   toast(t("promptCopied"),3500);
   clearTimeout(feedback);
   action.firstChild.setAttribute("d",shapes.check);
   feedback=setTimeout(()=>action.firstChild.setAttribute("d",shapes.copy),1800);
  };
  $("examples").append(button);
 }
}

function indexItem(r){
 const keys=[r.title,r.slug,...(r.keywords||[])];
 if(localTitles[r.slug])keys.push(localTitles[r.slug]);
 const aliases=r.library==="lucide"?interfaceAliases:brandNames;
 if(Object.hasOwn(aliases,r.slug))keys.push(...aliases[r.slug]);
 if(r.slug==="openai")keys.push("ChatGPT","GPT");
 if(r.slug==="tiktok")keys.push("国际版抖音");
 if(filters.ai[1](r))keys.push("AI");
 return [...new Set([...keys,r.file].map(norm).filter(Boolean))];
}
for(const r of icons)index.push(indexItem(r));
const bySource={
 svg:["品牌标识 · 使用前请核对授权","https://github.com/HeyHuazi/SVGLOGO#版权声明"],
 arc:["CC BY-SA 4.0","https://creativecommons.org/licenses/by-sa/4.0/"],
 nv:["CC BY 4.0","https://creativecommons.org/licenses/by/4.0/"],
 pay:["CC0 1.0","https://github.com/orzFly/payment-webfont-cn/blob/f699522215d4a22d58e728a663a2f8705588e1d1/DISCLAIMER"],
 thesvg:["CC0-1.0","https://github.com/glincker/thesvg/blob/main/LICENSING.md"],
 lobe:["MIT (Lobe Icons)","https://github.com/lobehub/lobe-icons/blob/master/LICENSE"],
 lucide:["ISC / MIT","https://lucide.dev/license"]
};
async function jsonFile(file){
 const res=await fetch("./catalog/"+file);
 if(!res.ok)throw Error("HTTP "+res.status);
 return res.json();
}
function expandManifest(data){
 const extra=[];
 for(const [file,rows] of data){
  if(!/^icons-[a-f0-9]{12}\.json$/.test(file))throw Error("Unexpected catalog file");
  rows.forEach(([library,slug,title,keywords,[light,dark],path,page],offset)=>{
   const [license,guidelines]=bySource[library];
   extra.push({library,slug,title,keywords,license,guidelines,page,attribution:library,
    file:library+"-"+slug+"-default.svg",variant:library==="arc"?"outline":library==="nv"?"silhouette":"default",
    source:path.startsWith("https://")?path:"https://cdn.jsdelivr.net/npm/"+path,
    backing:{"":light,dark},display:{background:"#ffffff",backplate:light},chunk:file,offset});
  });
 }
 for(const r of extra){
  index.push(indexItem(r));allIds.push(icons.length);icons.push(r);
 }
 // Mix popular Chinese and AI brands into the first page after the original favorites.
 const start=allIds.findIndex(i=>domesticSources.has(icons[i].library));
 // The build appends the domestic collection as a contiguous group.
 if(start>=0)allIds.splice(featuredCount+64,0,...allIds.splice(start));
 const featured=allIds.splice(featuredCount,24);
 allIds.splice(24,0,...featured);
}
function loadChunk(file){
 if(!chunks.has(file)){
  const job=jsonFile(file).catch(e=>{chunks.delete(file);throw e});
  chunks.set(file,job);
 }
 return chunks.get(file);
}
async function hydrate(r){
 if(r.uri)return;
 const svg=(await loadChunk(r.chunk))[r.offset];
 if(typeof svg!=="string"||!svg.includes("<svg"))throw Error("Missing icon");
 const bytes=enc.encode(svg);
 let binary="";
 for(let i=0;i<bytes.length;i+=8192)binary+=String.fromCharCode(...bytes.subarray(i,i+8192));
 r.uri="data:image/svg+xml;base64,"+btoa(binary);
}
function message(label="",retry){
 const el=$("status");el.hidden=!label;el.textContent=label;
 el.classList.toggle("pending",!!label&&!retry&&catalogState!=="error"&&location.protocol!=="file:");
 if(retry){
  const button=node("button",t("retry"));
  button.onclick=retry;el.append(button);
 }
}
const publishedTotal=$("summary").querySelector("strong").textContent;
let catalogState="initial";
async function loadCatalog(){
 catalogState="loading";
 message(t("loadingCatalog"));
 try{
  const [data,notices]=await Promise.all([jsonFile("index.json?v=2"),jsonFile("notices.json?v=2")]);
  for(const key of domesticSources){
   if(!notices[key])throw Error("Missing collection credit");
   credits[key]=notices[key];
  }
  expandManifest(data);
  catalogState="ready";
 }catch{
  catalogState="error";
 }
 buildCollections();
 render();
}
function paginate(){
 const el=$("pager"),total=Math.ceil(matches.length/PAGE_SIZE);
 el.hidden=total<2;el.replaceChildren();
 if(total<2)return;
 function add(n,text){
  const btn=node("button",text);
  btn.disabled=n<1||n>total;
  if(text!==String(n))btn.className="page-step";
  btn.setAttribute("aria-label",text===String(n)?t("page",{n}):text);
  if(n===page)btn.setAttribute("aria-current","page");
  btn.onclick=()=>{
   if(n===page)return;
   page=n;render();document.querySelector(".bar").scrollIntoView({block:"start"});
  };
  el.append(btn);
 }
 add(page-1,t("previous"));
 const start=Math.min(Math.max(2,page-1),Math.max(2,total-3));
 add(1,"1");
 if(start>2)el.append(node("span","…"));
 for(let n=start;n<=Math.min(total-1,start+2);n++)add(n,String(n));
 if(total>start+3)el.append(node("span","…"));
 add(total,String(total));
 add(page+1,t("next"));
}
function resetPage(){page=1;render()}
function filterResults(query){
 $("collectionBar").hidden=!collection;
 $("collectionName").textContent=collection?t(collection):"";
 for(const button of $("collections").children)tab(button,collection===button.dataset.group);
 const byTerm=allIds.filter(i=>(!selectedOnly||pick.has(i))&&(!query||index[i].some(k=>k.includes(query))));
 const list=provider==="all"?byTerm:byTerm.filter(i=>icons[i].library===provider);
 for(const btn of $("filters").children){
  const k=btn.dataset.lib;
  tab(btn,!collection&&k===current);
  btn.querySelector("b").textContent=list.filter(i=>filters[k][1](icons[i])).length.toLocaleString("en-US");
 }
 const match=filters[current][1];
 matches=collection?collectionIds.get(collection):list.filter(i=>match(icons[i]));
 if(current==="cn"&&!query){
  const priority=i=>localOrder.get(icons[i].slug)??(domesticSources.has(icons[i].library)?90:100);
  matches.sort((a,b)=>priority(a)-priority(b));
 }
 if(query){
  const rank=i=>norm(icons[i].title)===query?0:index[i].includes(query)?1:index[i].some(k=>k.startsWith(query))?2:3;
  matches.sort((a,b)=>rank(a)-rank(b));
 }
 page=Math.min(page,Math.ceil(matches.length/PAGE_SIZE))||1;
 visible=matches.slice((page-1)*PAGE_SIZE,page*PAGE_SIZE);
 $("provider").classList.toggle("active",provider!=="all");
 syncProvider();
 for(const button of document.querySelectorAll(".popular button"))tab(button,query===norm(button.textContent));
 const total=icons.length.toLocaleString("en-US");
 const count=matches.length.toLocaleString("en-US");
 if(selectedOnly)$("summary").textContent=t("selectedSummary",{n:pick.size,count});
 else if(collection||query||current!=="all"||provider!=="all")$("summary").textContent=t("results",{count,total});
 else{
  const [before,after]=t("summary").split("{total}");
  // Keep the published count while the full catalog replaces the offline sample.
  const pending=location.protocol!=="file:"&&(catalogState==="initial"||catalogState==="loading");
  $("summary").replaceChildren(before,node("strong",pending?publishedTotal:total),after);
 }
 paginate();
}
const raw=item=>Uint8Array.from(atob(item.uri.split(",")[1]),s=>s.charCodeAt(0));
const metadata=ids=>JSON.stringify(ids.map(i=>{const {uri,keywords,backing,chunk,offset,exports:formats,...m}=icons[i];return {...m,exports:{svg:m.file}}}),null,2);
function titleFor(r){
 const local=current==="cn"&&localTitles[r.slug]||r.title;
 if(language==="zh-CN"||r.library==="lucide"||!Object.hasOwn(brandNames,r.slug))return local;
 if(current!=="cn"&&!/\p{Script=Han}/u.test(r.title)&&!(language==="zh-TW"&&localTitles[r.slug]))return local;
 const [traditional,english,japanese]=brandNames[r.slug];
 if(language==="zh-TW")return traditional;
 return language==="ja"&&japanese?japanese:english;
}
const caption=r=>[names[r.library],variants[r.variant]??r.variant].filter(Boolean).join(" · ");
function toast(msg,duration=2300){
 $("toast").textContent=msg;$("toast").hidden=false;clearTimeout(timer);timer=setTimeout(()=>$("toast").hidden=true,duration);
}
function save(name,bytes,type){
 const url=URL.createObjectURL(new Blob([bytes],{type})),a=node("a");
 a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
}
// Keep license text with single icons too. A trailing XML comment does not affect rendering.
function single(r){
 let license=credits[r.attribution];
 if(domesticSources.has(r.library))license=r.title+" · "+r.page+"\n"+license;
 if(!license)return raw(r);
 return enc.encode(dec.decode(raw(r))+"\n<!-- @license\n"+license.replace(/-{2,}/g,s=>s.split("").join(" "))+"\n-->\n");
}
function download(i){save(icons[i].file,single(icons[i]),"image/svg+xml");toast(t("downloaded",{name:icons[i].file}))}
async function copyText(content,title,description,label=title){
 try{
  await navigator.clipboard.writeText(content);
  return true;
 }catch{
  $("toast").hidden=true;
  const dialog=$("manual"),area=dialog.querySelector("textarea");
  $("manualTitle").textContent=t(title);
  $("manualText").textContent=t(description);
  area.setAttribute("aria-label",t(label));
  area.value=content;
  dialog.showModal();
  area.focus();
  area.select();
  return false;
 }
}
async function copy(i){
 if(!await copyText(dec.decode(single(icons[i])),"manualTitle","manualText","code"))return;
 if($("detail").open)$("detail").close();
 toast(t("copied",{name:titleFor(icons[i])}));
}
let installTimer,installSource="github";
const installSources=document.querySelectorAll(".install-sources input");
function renderInstallPrompt(){
 const prompt=installSource==="skillhub"
  ?t("hubPrompt",{id:$("skillHubSource").pathname.slice("/skills/".length)})
  :t("installPrompt",{url:$("skillSource").href});
 for(const radio of installSources)radio.checked=radio.value===installSource;
 const [intro,...lines]=prompt.split("\n");
 $("heroInstallText").replaceChildren(node("strong",intro),"\n"+lines.join("\n"));
 $("installText").textContent=prompt;
}
function resetInstall(){
 clearTimeout(installTimer);
 $("copyInstall").querySelector(".install-icon").replaceChildren(icon("copy"));
 $("skillDialog").querySelector('[data-copy="installText"]').replaceChildren(icon("copy"),t("skillCopy"));
}
for(const radio of installSources)radio.onchange=()=>{
 installSource=radio.value;
 $("toast").hidden=true;
 resetInstall();
 renderInstallPrompt();
};
$("copyInstall").onclick=async()=>{
 resetInstall();
 const prompt=$("heroInstallText").textContent;
 if(!await copyText(prompt,"copyInstall","manualInstall")||prompt!==$("heroInstallText").textContent)return;
 $("copyInstall").querySelector(".install-icon").replaceChildren(icon("check"));
 installTimer=setTimeout(resetInstall,2500);
 toast(t("installCopied"),4500);
};
const skillDialog=$("skillDialog");
$("openSkill").onclick=()=>skillDialog.showModal();
for(const button of skillDialog.querySelectorAll("[data-copy]")){
 let timer;
 button.onclick=async()=>{
  const key=button.dataset.copy, text=$(key).textContent;
  if(!await copyText(text,key==="installText"?"copyInstall":"copyExample","manualInstall")||text!==$(key).textContent)return;
  clearTimeout(timer);
  button.replaceChildren(icon("check"),t("skillDone"));
  timer=setTimeout(()=>button.replaceChildren(icon("copy"),t("skillCopy")),2200);
 };
}
function showLinkedSkill(){
 if(location.hash==="#skill"&&!skillDialog.open)skillDialog.showModal();
}
window.addEventListener("hashchange",showLinkedSkill);
skillDialog.addEventListener("close",()=>{
 if(location.hash==="#skill"&&location.protocol!=="file:")history.replaceState(null,"",location.pathname+location.search);
});
function artImage(i){
 const img=node("img");img.src=icons[i].uri;img.alt=titleFor(icons[i]);img.loading="lazy";img.draggable=false;return img;
}
function adaptArt(art,i){
 const plate=$("smart").checked&&icons[i].backing?.[$("bg").value];
 art.classList.toggle("adapted",!!plate);art.style.setProperty("--backing",plate||"transparent");
 art.title=plate?t("previewActive"):"";
}
function adapt(){
 const bg=$("bg").value;
 syncBackground();
 $("grid").className="grid "+bg+(isList?" list":"");$("smart").disabled=bg==="checker";
 $("dot").className=bg==="checker"?"checkerboard":"";
 $("dot").style.backgroundColor=bg==="target"?background:bg==="dark"?"#242427":bg==="checker"?"":"#fff";
 for(const card of $("grid").querySelectorAll(".card"))adaptArt(card.querySelector(".art"),+card.dataset.id);
}
function detail(i){
 const r=icons[i],art=node("div","","art flex");
 opened=i;$("detailName").textContent=titleFor(r);$("detailArt").className=$("bg").value;
 art.style.justifyContent="center";art.append(artImage(i));adaptArt(art,i);$("detailArt").replaceChildren(art);
 const license=/^(品牌标识|Douyin brand asset|See brand terms|brand-use)/.test(r.license)?t("brandTerms"):r.license;
 $("origin").textContent=[caption(r),license].filter(Boolean).join(" · ");
 $("link").hidden=!/^https:\/\//.test(r.page||"");
 if(!$("link").hidden)$("link").href=r.page;
 $("detail").showModal();
}
function sync(){
 $("count").textContent=pick.size;$("count").classList.toggle("filled",!!pick.size);
 $("select").disabled=loading||!visible.length;
 $("select").textContent=visible.length&&visible.every(i=>pick.has(i))?t("deselectPage"):t("selectPage");
 $("export").disabled=loading||!visible.length;
 $("export").title=t("exportHint",{n:visible.length});
 $("dock").hidden=!pick.size;
 $("chosen").textContent=selectedOnly?t("back"):t("chosen",{n:pick.size});
 $("thumbs").replaceChildren(...[...pick].slice(0,4).map(i=>{
  const img=artImage(i);img.style.backgroundColor=icons[i].backing?.[""]||"white";return img;
 }));
 for(const el of $("grid").querySelectorAll(".card")){
  const yes=pick.has(+el.dataset.id);
  el.classList.toggle("chosen",yes);el.querySelector(".art").setAttribute("aria-pressed",String(yes));
 }
}
function toggle(i){
 if(pick.has(i))pick.delete(i);else pick.add(i);
 selectedOnly?render():sync();
}
function tab(el,yes){el.classList.toggle("on",yes);el.setAttribute("aria-pressed",String(yes))}
async function render(){
 const version=++revision;
 const query=norm($("find").value);
 $("reset").hidden=!$("find").value;
 $("key").hidden=!$("reset").hidden;
 filterResults(query);
 tab($("picked"),selectedOnly);tab($("all"),!selectedOnly);
 tab($("tiles"),!isList);tab($("rows"),isList);
 $("linoroute").hidden=!!collection||!!query||selectedOnly||current!=="all"||provider!=="all";
 $("grid").replaceChildren();$("empty").hidden=!!visible.length||catalogState==="loading";
 $("emptyTitle").textContent=selectedOnly&&!pick.size?t("noSelection"):t("noMatches");
 $("showAll").textContent=selectedOnly?t("back"):t("showAll");
 $("emptyHint").textContent=selectedOnly&&!pick.size?t("pickHint"):t("searchHint");
 if(catalogState==="error")message(t("catalogError"),loadCatalog);
 else if(catalogState==="ready")message();
 else if(catalogState==="loading")message(t("loadingCatalog"));
 else if(location.protocol==="file:")message(t("offline"));
 loading=visible.some(i=>!icons[i].uri);
 if(loading){
  sync();message(t("loadingIcons"));
  // Keep the first rows usable even on a slow connection to the catalog.
  if(page===1&&!query&&!selectedOnly&&current==="all"&&provider==="all"){
   drawCards(visible.filter(i=>icons[i].uri));
  }
  try{
   await Promise.all(visible.map(i=>hydrate(icons[i])));
  }catch{
   if(version===revision)message(t("pageError"),()=>{buildCollections();render()});
   return;
  }
  if(version!==revision)return;
  loading=false;message();
 }
 drawCards(visible);
}
function drawCards(ids){
 const fragment=document.createDocumentFragment();
 for(const i of ids){
  const r=icons[i],article=node("article","","card"),art=node("button","","art"),tick=node("span","","tick");
  const meta=node("div","","meta"),name=node("button","","name"),links=node("div","","links");
  const label=titleFor(r);
  article.dataset.id=i;art.setAttribute("aria-label",t("selectIcon",{name:label})+" · "+names[r.library]);art.onclick=()=>toggle(i);
  tick.append(icon("check"));art.append(artImage(i),tick);
  name.title=t("details",{name:label});name.onclick=()=>detail(i);
  const source=node("small",names[r.library]);
  const variant=variants[r.variant]??r.variant;
  if(variant)source.append(node("span"," · "+variant));
  name.append(node("strong",label),source);
  links.append(tool("copy",t("copyIcon",{name:label}),()=>copy(i)),tool("download",t("downloadIcon",{name:label}),()=>download(i)));
  const inspect=tool("expand",t("inspect",{name:label}),()=>detail(i));inspect.classList.add("inspect");
  meta.append(name,links);article.append(art,meta,inspect);fragment.append(article);
 }
 $("grid").replaceChildren(fragment);adapt();sync();
}

// Small, uncompressed ZIP archives. Names are encoded in UTF-8.
const crcTable=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n});
function makeZip(files){
 const data=[],index=[];let pos=0,idx=0;
 const header=(...values)=>{const buf=new Uint8Array(values.reduce((n,v)=>n+v[0],0));const view=new DataView(buf.buffer);let off=0;for(const [size,num] of values){size===2?view.setUint16(off,num,true):view.setUint32(off,num,true);off+=size}return buf};
 const s=n=>[2,n],l=n=>[4,n];const d=new Date(),time=(d.getHours()<<11)|(d.getMinutes()<<5)|(d.getSeconds()>>1),date=((d.getFullYear()-1980)<<9)|((d.getMonth()+1)<<5)|d.getDate();
 for(const [name,bytes] of files){
  const filename=enc.encode(name);let crc=-1;for(const ch of bytes)crc=crcTable[(crc^ch)&255]^(crc>>>8);
  const common=[s(20),s(2048),s(0),s(time),s(date),l((crc^-1)>>>0),l(bytes.length),l(bytes.length),s(filename.length),s(0)];
  const h=header(l(0x04034b50),...common),entry=header(l(0x02014b50),s(20),...common,s(0),s(0),s(0),l(0),l(pos));
  data.push(h,filename,bytes);index.push(entry,filename);pos+=h.length+filename.length+bytes.length;idx+=entry.length+filename.length;
 }
 const n=files.length;
 return new Blob([...data,...index,header(l(0x06054b50),s(0),s(0),s(n),s(n),l(idx),l(pos),s(0))],{type:"application/zip"})
}
function bundle(ids){
 if(!ids.length)return;
 const files=ids.map(i=>[icons[i].file,raw(icons[i])]);files.push(["sources.json",enc.encode(metadata(ids))]);
 for(const [key,notice] of Object.entries(credits))if(ids.some(i=>icons[i].attribution===key))files.push(["LICENSE-"+key+".txt",enc.encode(notice)]);
 save("selected-icons.zip",makeZip(files),"application/zip");toast(t("packed",{n:ids.length}))
}



// Prefer explicit links from the README over the last language chosen on this device.
const languageKey="svg-picker.language";
const localeLinks=[
 ["zh_CN","","安装","提示词"],
 ["zh_TW","zh-Hant","安裝","提示詞"],
 ["en_US","en","installation","prompts"],
 ["ja_JP","ja","インストール","プロンプト集"]
];
function initialLanguage(){
 const requested=new URLSearchParams(location.search).get("lang");
 if(locales.includes(requested))return requested;
 try{
  const saved=localStorage.getItem(languageKey);
  if(locales.includes(saved))return saved;
 }catch{} // Storage can be unavailable for file previews or private browsing.
 return locales[0];
}
let language=initialLanguage();
function t(key,values={}){
 const text=messages[key][locales.indexOf(language)];
 return text.replace(/\{(\w+)\}/g,(_,k)=>values[k]??"{"+k+"}");
}

function updateThemeLabel(){
 const dark=document.documentElement.classList.contains("night");
 const title=t(dark?"lightMode":"darkMode");
 $("night").replaceChildren(icon(dark?"sun":"moon"));
 $("night").title=title;
 $("night").setAttribute("aria-label",title);
}
function translatePage(){
 document.documentElement.lang=language;
 document.querySelector("author-codes").lang=language;
 document.title=t("title");
 const [ogLocale,readme,section,prompts]=localeLinks[locales.indexOf(language)];
 const canonical="https://svg.quizwink.com/"+(language===locales[0]?"":"?lang="+language);
 document.querySelector('link[rel="canonical"]').href=canonical;
 document.querySelector('meta[name="description"]').content=t("description");
 for(const [key,value] of Object.entries({locale:ogLocale,url:canonical,title:document.title,description:t("description"),"image:alt":t("imageAlt")})){
  document.querySelector('meta[property="og:'+key+'"]').content=value;
 }
 const repoPage=project+(readme?"/blob/main/i18n/README."+readme+".md":"");
 $("guideLink").href=repoPage+"#"+section;
 $("morePrompts").href=$("skillPrompts").href=repoPage+"#"+prompts;
 renderInstallPrompt();
 // Update text nodes in place so that service links, counters and SVG icons survive.
 for(const el of document.querySelectorAll("[data-text]")){
  const text=[...el.childNodes].find(n=>n.nodeType===Node.TEXT_NODE);
  text.nodeValue=t(el.dataset.text);
 }
 for(const el of document.querySelectorAll("[data-label]"))el.setAttribute("aria-label",t(el.dataset.label));
 for(const el of document.querySelectorAll("[data-hint]"))el.title=t(el.dataset.hint);
 $("find").placeholder=t("search");
 updateThemeLabel();
 names.cn=t("featured");
 names.local=t("local");
 names.all=t("all");
 for(const option of $("provider").options)if(option.value!=="all")option.textContent=names[option.value];
 syncBackground();
 for(const [key,id] of Object.entries(variantKeys))variants[key]=t(id);
 for(const btn of $("filters").children)btn.firstChild.nodeValue=t(filters[btn.dataset.lib][0]);
 for(const btn of languageButtons){
  const active=btn.dataset.lang===language;
  btn.setAttribute("aria-pressed",String(active));
  if(active)$("languageName").textContent=btn.textContent;
 }
}
const languageButtons=[...$("languages").querySelectorAll("button")];
function setMenu(open,focus=false){
 $("languages").hidden=!open;
 $("language").setAttribute("aria-expanded",String(open));
 if(focus){
  const target=open?languageButtons.find(b=>b.dataset.lang===language):$("language");
  target.focus({preventScroll:true});
 }
}
for(const btn of languageButtons){
 btn.append(icon("check"));
 btn.onclick=()=>{
  setMenu(false,true);
  language=btn.dataset.lang;
  try{localStorage.setItem(languageKey,language)}catch{}
  if(location.protocol!=="file:"){
   const url=new URL(location.href);
   url.searchParams.set("lang",language);
   history.replaceState(null,"",url);
  }
  clearTimeout(timer);
  resetInstall();
  $("toast").hidden=true;
  translatePage();
  render();
 };
}
$("language").onclick=()=>setMenu($("languages").hidden,true);
const languageBox=$("language").parentElement;
languageBox.onkeydown=e=>{
 if(e.key==="Escape"&&!$("languages").hidden){e.preventDefault();setMenu(false,true);return}
 if(!["ArrowDown","ArrowUp","Home","End"].includes(e.key))return;
 e.preventDefault();
 if($("languages").hidden){setMenu(true,true);return}
 const i=languageButtons.indexOf(document.activeElement),n=languageButtons.length;
 const next=e.key==="Home"?0:e.key==="End"?n-1:(i+(e.key==="ArrowUp"?-1:1)+n)%n;
 languageButtons[next].focus();
};
// Some browsers move focus off a button on pointer down, before its click.
document.addEventListener("focusin",e=>{if(!$("languages").hidden&&!languageBox.contains(e.target))setMenu(false)});
document.addEventListener("pointerdown",e=>{if(!$("languages").hidden&&!languageBox.contains(e.target))setMenu(false)});

for(const [k,[label]] of Object.entries(filters)){
 const btn=node("button",t(label));btn.dataset.lib=k;btn.append(node("b","0"));
 btn.onclick=()=>{collection="";current=k;updateCategory();resetPage()};$("filters").append(btn);
}
for(const k of ["thesvg","lobe","cn","svg","arc","nv","pay","simple","lucide"])$("provider").add(new Option(names[k]||t("featured"),k));
$("provider").onchange=()=>{collection="";provider=$("provider").value;resetPage()};
function updateCategory(){
 if(location.protocol==="file:")return;
 const url=new URL(location.href);
 if(current==="all")url.searchParams.delete("category");
 else url.searchParams.set("category",current);
 url.hash="";history.replaceState(null,"",url);
}
async function show(picked,restore=true){
 expandPanel(null);
 if(picked)previousView={current,provider,page,collection,query:$("find").value,y:window.scrollY};
 const target=restore&&selectedOnly&&!picked?previousView:null;
 selectedOnly=picked;
 collection=target?.collection??"";
 current=target?.current??"all";
 provider=$("provider").value=target?.provider??"all";
 $("find").value=target?.query??"";
 page=target?.page??1;
 updateCategory();
 const drawing=render(),version=revision;
 await drawing;
 if(version===revision)window.scrollTo(0,target?.y??0);
}
for(const button of document.querySelectorAll(".popular button")){
 button.onclick=()=>{
  const value=button.classList.contains("on")?"":button.textContent;
  expandPanel(null);
  if(collection||selectedOnly||current!=="all"||provider!=="all"){
   selectedOnly=false;
   collection="";
   current=provider=$("provider").value="all";
   updateCategory();
  }
  $("find").value=value;
  resetPage();
 };
}
$("smart").checked=auto;
if(background!=="#ffffff"){
 $("bg").add(new Option(background,"target",true,true));
 document.documentElement.style.setProperty("--target",background);
}
$("find").oninput=()=>{expandPanel(null);collection="";resetPage()};$("reset").onclick=()=>{$("find").value="";$("find").focus();resetPage()};
$("close").onclick=()=>$("manual").close();
$("smart").onchange=adapt;
$("bg").onchange=()=>{customBackground=true;adapt()};

// Keep the select as the value source and intrinsic width, including translated options.
function glassSelect(select){
 if(!("inert" in HTMLElement.prototype))return ()=>{};
 const box=select.parentElement,button=node("button","","glass-control"),value=node("span");
 const menu=node("div","","glass-options");
 menu.id=select.id+"-options";
 menu.setAttribute("role","listbox");
 menu.inert=true;
 button.type="button";
 button.setAttribute("role","combobox");
 button.setAttribute("aria-controls",menu.id);
 button.setAttribute("aria-expanded","false");
 button.dataset.label=menu.dataset.label=select.dataset.label;
 button.append(value);
 box.append(button,menu);
 select.inert=true;
 let active=-1,letters="",lastKey=0;
 function position(){
  const r=box.getBoundingClientRect(),below=innerHeight-r.bottom-20,above=r.top-20;
  const up=below<menu.scrollHeight+2&&above>below;
  menu.classList.toggle("above",up);
  menu.classList.toggle("right",r.left+menu.offsetWidth>innerWidth-10);
  menu.style.maxHeight=Math.max(60,up?above:below)+"px";
 }
 function highlight(i){
  const row=menu.children[i];
  if(!row)return;
  menu.children[active]?.classList.remove("highlighted");
  active=i;
  row.classList.add("highlighted");
  button.setAttribute("aria-activedescendant",row.id);
  const top=row.offsetTop-6,bottom=row.offsetTop+row.offsetHeight+6;
  if(top<menu.scrollTop)menu.scrollTop=top;
  else if(bottom>menu.scrollTop+menu.clientHeight)menu.scrollTop=bottom-menu.clientHeight;
 }
 function close(){
  menu.inert=true;
  button.setAttribute("aria-expanded","false");
  button.removeAttribute("aria-activedescendant");
  removeEventListener("resize",position);
  removeEventListener("scroll",position);
  letters="";
 }
 function choose(i){
  close();
  button.focus({preventScroll:true});
  if(i===select.selectedIndex)return;
  select.selectedIndex=i;
  select.dispatchEvent(new Event("change",{bubbles:true}));
 }
 function open(){
  menu.replaceChildren();
  for(const option of select.options){
   const i=option.index,row=node("div",option.label);
   row.id=menu.id+"-"+i;
   row.setAttribute("role","option");
   row.setAttribute("aria-selected",String(option.selected));
   if(select.id==="bg")row.prepend(node("i","","sample "+option.value));
   row.append(icon("check"));
   row.onclick=()=>choose(i);
   menu.append(row);
  }
  position();
  menu.inert=false;
  button.setAttribute("aria-expanded","true");
  highlight(select.selectedIndex);
  addEventListener("resize",position);
  addEventListener("scroll",position,{passive:true});
 }
 button.onclick=()=>{button.focus({preventScroll:true});menu.inert?open():close()};
 menu.onmousedown=e=>e.preventDefault();
 button.onkeydown=e=>{
  if(e.metaKey||e.ctrlKey||e.altKey||e.isComposing)return;
  const key=e.key;
  if(key==="Tab"){close();return}
  if(key==="Escape"){if(!menu.inert){e.preventDefault();close()}return}
  if(key==="Enter"||key===" "){
   e.preventDefault();
   if(!e.repeat)menu.inert?open():choose(active);
   return;
  }
  const last=select.length-1;
  if(["Home","End","ArrowDown","ArrowUp"].includes(key)){
   e.preventDefault();
   if(menu.inert)open();
   highlight(key==="Home"?0:key==="End"?last:Math.min(last,Math.max(0,active+(key==="ArrowUp"?-1:1))));
  }else if(key.length===1&&key!=="/"){
   const now=performance.now();
   letters=(now-lastKey<650?letters:"")+key.toLowerCase();
   lastKey=now;
   const i=Array.from(select.options).findIndex(o=>o.label.toLowerCase().startsWith(letters));
   if(i>=0){if(menu.inert)open();highlight(i)}
  }
 };
 function outside(e){if(!menu.inert&&!box.contains(e.target))close()}
 document.addEventListener("pointerdown",outside);
 document.addEventListener("focusin",outside);
 return ()=>{value.textContent=select.selectedOptions[0].label};
}
const syncProvider=glassSelect($("provider")),syncBackground=glassSelect($("bg"));
$("select").onclick=()=>{
 const remove=visible.every(i=>pick.has(i));
 visible.forEach(i=>remove?pick.delete(i):pick.add(i));selectedOnly?render():sync();
};
$("clear").onclick=()=>{pick.clear();selectedOnly?show(false):sync()};
function collect(ids){if(ids.length===1)download(ids[0]);else bundle(ids)}
$("save").onclick=()=>collect([...pick]);$("export").onclick=()=>collect(visible);
$("sources").onclick=()=>save("sources.json",enc.encode(metadata(allIds)),"application/json");
$("all").onclick=$("showAll").onclick=()=>show(false);
document.querySelector(".brand").onclick=e=>{e.preventDefault();show(false,false)};
$("picked").onclick=$("chosen").onclick=()=>show(!selectedOnly);
$("rows").onclick=()=>{isList=true;render()};
$("tiles").onclick=()=>{isList=false;render()};
$("guide").onclick=$("help").onclick=()=>$("guideDialog").showModal();
$("copy").onclick=()=>copy(opened);$("download").onclick=()=>{download(opened);$("detail").close()};
for(const d of document.querySelectorAll("dialog")){
 d.querySelector(".close").onclick=()=>d.close();
 d.onclick=e=>{if(e.target===d){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()}};
}
$("night").onclick=$("theme").onclick=()=>{
 const night=document.documentElement.classList.toggle("night");
 updateThemeLabel();
 if(!customBackground)$("bg").value=night?"dark":"";
 adapt();
};
document.addEventListener("keydown",e=>{
 if(document.querySelector("dialog[open]")||e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.key==="/"&&document.activeElement!==$("find")){e.preventDefault();$("find").focus()}
 if(e.key==="Escape"&&document.activeElement===$("find")){$("find").value="";$("find").blur();resetPage()}
});
buildExamples();
translatePage();
showLinkedSkill();
const requestedCategory=new URLSearchParams(location.search).get("category");
if(Object.hasOwn(filters,requestedCategory))current=requestedCategory;
render();
if(location.protocol!=="file:")loadCatalog();else buildCollections();
