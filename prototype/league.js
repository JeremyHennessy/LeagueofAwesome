
"use strict";
function isReviewed(e){return e.review_status==="transcript_reviewed"||e.review_status==="script_reviewed"}

function counts(episodes){return {total:episodes.length,reviewed:episodes.filter(isReviewed).length,video:episodes.filter(e=>e.video_review_status==="reviewed").length}}

function searchItems(items,query,fields){const terms=query.toLowerCase().trim().split(/\s+/).filter(Boolean);return items.filter(item=>{const hay=fields.map(k=>Array.isArray(item[k])?item[k].join(" "):String(item[k]??"")).join(" ").toLowerCase();return terms.every(t=>hay.includes(t))})}

function filterEpisodes(items,query,status){return searchItems(items.filter(e=>status==="all"||(status==="reviewed"?isReviewed(e):e.review_status===status)),query,["id","date","review_note","themes","review_motifs"])}

function plainMarkdown(s){return s.replace(/\[([^\]]+)\]\([^)]+\)/g,"$1").replace(/\*\*/g,"")}

function projectRows(markdown){return markdown.split(/\r?\n/).filter(s=>s.startsWith("| ")).slice(1).map(line=>{const c=line.trim().slice(1,-1).split("|").map(x=>x.trim());if(c.length!==5)throw Error("Unexpected project register row");const source=c[3].match(/\[[^\]]+\]\((https?:\/\/[^)]+)\)/);const dossier=c[4].match(/\[[^\]]+\]\((projects\/P\d{3}-[a-z0-9-]+\.md)\)/);return {name:plainMarkdown(c[0]),status:plainMarkdown(c[1]),evidence:plainMarkdown(c[2]),source:source?source[1]:null,note:plainMarkdown(c[4]),dossier:dossier?dossier[1]:null}})}

function powerDraft(skill,benefit,firstStep){return "My power move: "+(skill.trim()||"Something I can offer")+"\nWho or what it could help: "+(benefit.trim()||"Still exploring")+"\nOne small next step: "+(firstStep.trim()||"Try one manageable experiment")}

function experimentDraft(idea,trial,timebox,evidence,boundary,starter=null){
 return [
  starter ? "PRIVATE EXPERIMENT PLAN — "+starter+" proposed mission starter" : "THE UNFINISHED DEPARTMENT — private experiment plan",
  "Idea: "+idea.trim(),
  "First test: "+trial.trim(),
  "Time box: "+timebox,
  "Evidence to look for: "+evidence.trim(),
  "Limits / permission: "+(boundary.trim()||"Keep it low-risk; get permission before involving others."),
  "Stop if the task exceeds the time box or permissions, or feels unsafe.",
  "After the test: What happened? What did I learn? Continue, revise, or stop?",
  "Status: Draft only — no approval, activity or outcome recorded."
 ].join("\n");
}

const el=id=>document.getElementById(id);
function node(tag,content,className){const n=document.createElement(tag);if(content!==undefined)n.textContent=content;if(className)n.className=className;return n}
function link(label,href){const n=node("a",label);n.href=href;return n}
function episodeCard(e){
 const item=node("article",undefined,"result");
 item.append(node("h3",e.date+" · "+e.id));
 const statuses={transcript_reviewed:"Transcript-like record reviewed",script_reviewed:"Script-like record reviewed",indexed_not_reviewed:"Indexed; awaiting review",unavailable_documented:"Unavailable; documented"};
 item.append(node("p",(statuses[e.review_status]||"Review status unknown")+" · "+(e.video_review_status==="reviewed"?"Video reviewed":"Video not fully reviewed"),"metadata"));
 item.append(node("p",e.review_note||"No individual analytical review recorded yet."));
 if(e.themes)item.append(node("p","Themes: "+e.themes,"small"));
 if(e.transcript_completeness==="partial_known")item.append(node("p","Known partial source; not a complete original transcript.","small"));
 if(/^https?:\/\//.test(e.archive_item_url||""))item.append(link("Candidate archive item (availability unverified)",e.archive_item_url));
 return item;
}
function projectCard(p){
 const item=node("article",undefined,"result");
 item.append(node("h3",p.name),node("p",p.status+" · Episode references: "+p.evidence,"metadata"),node("p",p.note));
 const links=node("p");
 if(p.source)links.append(link("Historical source / lead",p.source));
 if(p.dossier){if(p.source)links.append(document.createTextNode(" · "));links.append(link("Research dossier","../archive/"+p.dossier))}
 if(links.childNodes.length)item.append(links);
 return item;
}
let episodes=[],projects=[],limit=24;
function renderEpisodes(){
 const found=filterEpisodes(episodes,el("episode-search").value,el("review-filter").value);
 el("episode-count").textContent="Showing "+Math.min(limit,found.length)+" of "+found.length+" matching records.";
 el("episode-list").replaceChildren(...found.slice(0,limit).map(episodeCard));
 el("more").hidden=found.length<=limit;
}
function renderProjects(){
 const found=searchItems(projects,el("project-search").value,["name","status","evidence","note"]);
 el("project-count").textContent=found.length+" historical entries match.";
 el("project-list").replaceChildren(...found.map(projectCard));
}
// A deliberate export, not a submission. Plain text stays on the user's device.
function exportText(value,filename){
 if(!value.trim())return;
 const url=URL.createObjectURL(new Blob([value],{type:"text/plain;charset=utf-8"}));
 const anchor=document.createElement("a");
 anchor.href=url;
 anchor.download=filename;
 document.body.append(anchor);
 try{anchor.click()}finally{
  anchor.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
 }
}
el("power-form").addEventListener("submit",e=>{
 e.preventDefault();
 el("draft").value=powerDraft(el("skill").value,el("benefit").value,el("step").value);
 el("power-export").disabled=false;
});
el("power-export").addEventListener("click",()=>exportText(el("draft").value,"league-power-move.txt"));
el("experiment-export").addEventListener("click",()=>exportText(el("experiment-draft").value,"league-experiment.txt"));
const starters={
 M001:{idea:"Make one confusing everyday task easier",trial:"Draft a short, accessible guide for a willing person or for my own use",evidence:"One concrete improvement; optional feedback from a willing person",boundary:"Use only my own or permissioned material. No identifying details or unsolicited contact."},
 M002:{idea:"Compare one everyday question from two perspectives",trial:"Write a small question and compare two relevant public sources",evidence:"Two source-linked perspectives and one useful finding; note uncertainty",boundary:"Use public information or freely consented contributions. Do not collect personal information."}
};
let activeStarter=null;
document.querySelectorAll("[data-mission-starter]").forEach(a=>a.addEventListener("click",()=>{
 const starter=starters[a.dataset.missionStarter];
 if(!starter)return;
 const fields=["idea","trial","evidence","boundary","experiment-draft"];
 if(fields.some(id=>el(id).value.trim())||el("timebox").value!=="30 minutes"){
  el("experiment-status").textContent="Your existing plan was preserved. Clear experiment fields if you want to load another starter.";
  return;
 }
 activeStarter=a.dataset.missionStarter;
 for(const [id,value] of Object.entries(starter))el(id).value=value;
 el("timebox").value="15 minutes";
 el("experiment-status").textContent="Starter loaded. Edit any field. Nothing has been sent or saved.";
}));
el("experiment-form").addEventListener("submit",e=>{
 e.preventDefault();
 const fields=["idea","trial","evidence"];
 if(fields.some(id=>!el(id).value.trim())){
  el("experiment-status").textContent="Add a nonblank idea, test and learning criterion.";
  el(fields.find(id=>!el(id).value.trim())).focus();
  return;
 }
 el("experiment-draft").value=experimentDraft(el("idea").value,el("trial").value,el("timebox").value,el("evidence").value,el("boundary").value,activeStarter);
 el("experiment-export").disabled=false;
 el("experiment-status").textContent="Draft ready. Nothing was sent or saved.";
});
el("experiment-form").addEventListener("reset",()=>{
 activeStarter=null;
 el("experiment-draft").value="";
 el("experiment-export").disabled=true;
 el("experiment-status").textContent="Experiment fields cleared.";
});
el("episode-search").addEventListener("input",()=>{limit=24;renderEpisodes()});
el("review-filter").addEventListener("change",()=>{limit=24;renderEpisodes()});
el("more").addEventListener("click",()=>{limit+=24;renderEpisodes()});
el("project-search").addEventListener("input",renderProjects);
async function load(){
 try{
  const [episodeResponse,projectResponse]=await Promise.all([fetch("../archive/episodes.json"),fetch("../archive/projects.md")]);
  if(!episodeResponse.ok||!projectResponse.ok)throw Error("Archive files unavailable");
  const data=await episodeResponse.json();
  if(!Array.isArray(data.episodes))throw Error("Invalid episode index");
  episodes=data.episodes;
  projects=projectRows(await projectResponse.text());
  const metric=counts(episodes);
  el("total").textContent=metric.total;el("reviewed").textContent=metric.reviewed;el("video").textContent=metric.video;el("projects-total").textContent=projects.length;
  renderEpisodes();renderProjects();
 }catch(error){
  el("episode-count").textContent="Archive could not load. Open the preview via a local HTTP server from the repository root, or use the source register.";
  el("project-count").textContent="Project data could not load.";
 }
}
load();
