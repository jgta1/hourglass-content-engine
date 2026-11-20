import test from 'node:test';
import assert from 'node:assert/strict';
import {inspectIdeas} from '../scripts/idea-review.mjs';
const proposal=()=>({ideas:[{id:'refund',recommended:true,viewer_stake:'The audience buys reports and needs accurate accountability.',opening_3s:{spoken:'A government report cost $440,000.',estimated_wpm:160,first_picture:'Contract value beside a report, then a challenged citation.',visible_claim:'$440,000 government report'},opening_beat:'The following sentence explains the references and why they matter.',opening_claim_ids:['C1'],claims:[{id:'C1',wording:'The supplier agreed to repay part of its fee.',source_url:'https://example.org/primary-report',checked_on:'2026-11-07',support_excerpt:'The supplier has agreed to repay the final instalment.',verification:'supported',event_status:'agreed'}]}]});
test('A brief opening and status-preserving supported proposal passes without claiming creative quality',()=>{const r=inspectIdeas(proposal());assert.equal(r.ok,true);assert.match(r.scope,/Source truth/);});
test('The actual fresh-Claude long first sentence cannot be advertised as a three-second hook',()=>{const p=proposal();p.ideas[0].opening_3s.spoken='Australia’s biggest bank said its AI was taking the calls. So it cut 45 jobs. The phones were getting busier.';assert.equal(inspectIdeas(p).ok,false);});
test('Agreement-to-repay evidence cannot silently become a completed repayment',()=>{const p=proposal();p.ideas[0].claims[0].wording='The supplier repaid the final contract instalment.';assert.ok(inspectIdeas(p).errors.some(x=>x.includes('completed')));p.ideas[0].claims[0].event_status='completed';assert.equal(inspectIdeas(p).ok,false,'agreement excerpt still blocks a falsely completed status');});
test('A story with an unresolved central claim cannot be the recommended idea',()=>{const p=proposal();p.ideas[0].claims[0].verification='pending';assert.equal(inspectIdeas(p).ok,false);p.ideas[0].recommended=false;assert.equal(inspectIdeas(p).ok,true);});
test('Visible-mechanism test warns without failing: missing, unlinked or attributed-only',()=>{
 const p=proposal();let r=inspectIdeas(p);assert.equal(r.ok,true);assert.ok(r.warnings.some(w=>w.includes('no visible_mechanism')));
 p.ideas[0].visible_mechanism='The repayment appears on the contract notice.';r=inspectIdeas(p);assert.ok(r.warnings.some(w=>w.includes('cites no claim IDs')));
 p.ideas[0].visible_mechanism={description:'The repayment appears on the contract notice.',claim_ids:['C1']};r=inspectIdeas(p);assert.equal(r.warnings.length,0);
 p.ideas[0].claims[0].verification='attributed';r=inspectIdeas(p);assert.equal(r.ok,true);assert.ok(r.warnings.some(w=>w.includes('attributed or pending')));
 p.ideas[0].visible_mechanism={description:'x',claim_ids:['C9']};assert.ok(inspectIdeas(p).warnings.some(w=>w.includes('unknown claim id C9')));
});
