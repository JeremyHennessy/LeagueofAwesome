// Reproduce the lexical candidate map from the pinned source; no download, upload or raw text output.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
const [sourcePath,indexPath='archive/creative-library/motif-concordance.json']=process.argv.slice(2);
if(!sourcePath)throw Error('Usage: node scripts/check_creative_concordance.mjs PATH_TO_PINNED_EPISODES_JSON [INDEX]');
const bytes=fs.readFileSync(sourcePath);
const sha=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
const data=JSON.parse(bytes.toString('utf8'));
const index=JSON.parse(fs.readFileSync(indexPath,'utf8'));
assert.equal(sha,index.source.blob_sha);
assert.equal(data.length,index.source.record_count);
const normal=x=>x.replace(/<[^>]*>/g," ").replace(/&(?:nbsp|#160);/gi," ").replace(/&#39;|&apos;|&#x27;/gi,"'").replace(/\s+/g," ");
assert.equal(new Set(index.motifs.map(x=>x.id)).size,index.motifs.length);
assert.equal(index.pattern_count,index.motifs.length);
for(const m of index.motifs){
 const rx=new RegExp(m.pattern,"i");
 const ids=data.filter(e=>rx.test(normal(e.description))).map(e=>e.identifier);
 assert.deepEqual(ids,m.record_ids,m.id);
 assert.equal(ids.length,m.record_count,m.id);
}
assert.equal(index.episodes.length,data.length);
for(let i=0;i<data.length;i++){
 const e=data[i],row=index.episodes[i];
 assert.equal(row.id,e.identifier);
 assert.equal(row.date,e.date);
 assert.deepEqual(row.motif_candidates,index.motifs.filter(m=>m.record_ids.includes(e.identifier)).map(m=>m.id));
}
assert.equal(index.patterns_with_hits,index.motifs.filter(m=>m.record_count>0).length);
assert.equal(index.patterns_without_hits,index.motifs.filter(m=>m.record_count===0).length);
assert.equal(index.records_with_any_candidate,index.episodes.filter(e=>e.motif_candidates.length>0).length);
console.log('PASS: '+data.length+' records, '+index.motifs.length+' lexical patterns; not contextual or audiovisual verification.');
