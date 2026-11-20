import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';import crypto from 'node:crypto';import {mediaLedgerErrors} from '../scripts/media-ledger-check.mjs';
test('A new film cannot freeze used media with a missing or empty ledger; unchanged registered bytes pass',async t=>{
 const p=await fs.mkdtemp(path.join(os.tmpdir(),'hg-media-proof-'));t.after(()=>fs.rm(p,{recursive:true,force:true}));await fs.writeFile(path.join(p,'index.html'),'<audio src="score.mp3"></audio>');await fs.writeFile(path.join(p,'score.mp3'),'fixture');
 assert.match((await mediaLedgerErrors(p,{required:true}))[0],/media_ledger_missing/);
 await fs.writeFile(path.join(p,'media-ledger.json'),'{"assets":[]}');assert.match((await mediaLedgerErrors(p,{required:true}))[0],/media_unregistered/);
 const record={file:'score.mp3',source:'original test fixture',usage_basis:'test only',sha256:crypto.createHash('sha256').update('fixture').digest('hex')};await fs.writeFile(path.join(p,'media-ledger.json'),JSON.stringify({assets:[record]}));assert.deepEqual(await mediaLedgerErrors(p,{required:true}),[]);
 await fs.writeFile(path.join(p,'score.mp3'),'changed');assert.match((await mediaLedgerErrors(p,{required:true}))[0],/media_bytes_changed/);
});
test('Code-only drawings do not invent media requirements and legacy examples keep their original contract',async t=>{
 const p=await fs.mkdtemp(path.join(os.tmpdir(),'hg-media-code-'));t.after(()=>fs.rm(p,{recursive:true,force:true}));await fs.writeFile(path.join(p,'index.html'),'<svg><path d="M0 0L1 1"/></svg>');assert.deepEqual(await mediaLedgerErrors(p,{required:true}),[]);await fs.writeFile(path.join(p,'index.html'),'<audio src="legacy.mp3"></audio>');assert.deepEqual(await mediaLedgerErrors(p),[]);
});
