import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';
import {counterClaimWarnings} from '../scripts/production-contract.mjs';
async function project(html,claims){const dir=await fs.mkdtemp(path.join(os.tmpdir(),'hg-counter-'));await fs.writeFile(path.join(dir,'index.html'),html);await fs.writeFile(path.join(dir,'claims.json'),JSON.stringify({claims}));return dir;}
const js=id=>`<script>HG.counter(tl,'#${id}',{at:1,to:10});</script>`;
test('Counters citing only supported claims pass; attributed figures are flagged as meters',async()=>{
 const claims=[{id:'C1',verification:'supported'},{id:'C2',verification:'attributed'}];
 let dir=await project('<text id="n" data-hg-claims="C1"></text>'+js('n'),claims);assert.deepEqual(await counterClaimWarnings(dir),[]);
 dir=await project('<text id="n" data-hg-claims="C2"></text>'+js('n'),claims);assert.match((await counterClaimWarnings(dir))[0],/counter_animates_unsupported_claim:#n:C2/);
});
test('Unlinked counters warn unless declared a dramatised clock',async()=>{
 let dir=await project('<text id="t"></text>'+js('t'),[]);assert.match((await counterClaimWarnings(dir))[0],/counter_claim_unlinked:#t/);
 dir=await project('<text id="t" data-hg-illustrative="call timer"></text>'+js('t'),[]);assert.deepEqual(await counterClaimWarnings(dir),[]);
 dir=await project('<text id="t" data-hg-claims="C9"></text>'+js('t'),[]);assert.match((await counterClaimWarnings(dir))[0],/counter_claim_unknown/);
});
