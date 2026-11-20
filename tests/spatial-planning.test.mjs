// Planning tests on two different outlines (frozen examples' own facts). They show the shot-plan
// method can express subject/viewpoint changes for other stories; they are not built or accepted films.
import test from 'node:test';import assert from 'node:assert/strict';
import fs from 'node:fs/promises';import path from 'node:path';import {fileURLToPath} from 'node:url';
import {validateShots} from '../scripts/visual-story.mjs';
const dir=path.join(path.dirname(fileURLToPath(import.meta.url)),'fixtures/spatial-planning');
for(const name of ['air-canada-plan.json','wifi-plan.json']){
 test('Planning test '+name+' is a complete shot plan with a changing relationship to its subject',async()=>{
  const plan=JSON.parse(await fs.readFile(path.join(dir,name),'utf8'));
  assert.match(plan.status,/PLANNING TEST ONLY/);
  const r=validateShots(plan,{required:true});assert.deepEqual(r.errors,[]);assert.deepEqual(r.warnings,[]);
  assert.ok(new Set(plan.shots.map(s=>s.subject)).size===plan.shots.length,'each shot meets a distinct subject or state');
  assert.ok(plan.beats[0].states.some(s=>!s.visible_label),'at least one nonverbal state');
 });
}
test('The rejected method (zooming one static card) is surfaced on the same outline',()=>{
 const flat={shots:[1,2,3].map(i=>({id:'S'+i,subject:'the chatbot reply card',viewer_relationship:'looking at the card',action:'the card is shown',visible_state:'card',handoff:'card',camera:{type:i===1?'cut':'move',at_sec:i*4,duration_sec:1,focus:[540,640],scale:i,reason:'closer'}}))};
 assert.equal(validateShots(flat).warnings.filter(w=>w.startsWith('shot_reframes_same_subject')).length,2);
});
