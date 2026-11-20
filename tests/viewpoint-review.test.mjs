import test from 'node:test';
import assert from 'node:assert/strict';
import {landingFrames,reviewErrors} from '../scripts/viewpoint-review.mjs';
// Regression from the 2026-11-07 fresh run: S5 promised "among the desks, at headset height"; the
// frame was the same overhead grid at a larger scale, and the coordinate-only shot check passed.
const shots=[{id:'S1'},{id:'S5'}];
test('Coordinates passing is not a viewpoint review: missing, pending, stale and not-delivered all block preview',()=>{
 assert.deepEqual(reviewErrors(null,{inputs:'a',shots}),['viewpoint_review_missing']);
 const r={frames_inputs_sha256:'a',shots:[{shot:'S1',verdict:'delivered',image_shows:'45 lit headsets seen from the end of the rows',reviewed_by:'agent',frame:'frame.png',frame_sha256:'0'.repeat(64)},{shot:'S5',verdict:'not_delivered',image_shows:'same overhead icon grid, only larger',reviewed_by:'operator',frame:'frame.png',frame_sha256:'0'.repeat(64)}]};
 assert.deepEqual(reviewErrors(r,{inputs:'b',shots}),['viewpoint_review_stale']);
 assert.deepEqual(reviewErrors(r,{inputs:'a',shots}),['viewpoint_not_delivered:S5']);
 r.shots[1]={shot:'S5',verdict:'pending'};assert.deepEqual(reviewErrors(r,{inputs:'a',shots}),['viewpoint_review_pending:S5']);
 r.shots[1]={shot:'S5',verdict:'delivered',image_shows:'ok',reviewed_by:'agent',frame:'frame.png',frame_sha256:'0'.repeat(64)};assert.deepEqual(reviewErrors(r,{inputs:'a',shots}),['viewpoint_review_incomplete:S5'],'a verdict needs a description of the actual image');
 r.shots[1].image_shows='eye-level row receding to a CALLS WAITING board';assert.deepEqual(reviewErrors(r,{inputs:'a',shots}),[]);
});
test('Each shot is reviewed on its last settled frame, not a before/during sample or the instant of the cut',()=>{
 const schedule=[{id:'S1',type:'cut',start:0,land:0,end:6},{id:'S2',type:'move',start:6,land:7.2,end:12},{id:'S3',type:'hold',start:12,end:15}];
 const frames=[{t:0,event:'ev-open',file:'a.png'},{t:6.9,event:'ev-line-during',file:'b.png'},{t:7.8,event:'ev-line',file:'c0.png'},{t:9.5,event:'ev-line-2',file:'c.png'},{t:11.9,event:'ev-next-before',file:'x.png'},{t:12.6,event:'ev-hold',file:'d.png'}];
 assert.deepEqual(landingFrames(schedule,frames).map(x=>x.frame),['a.png','c.png','d.png']);
});
