import test from 'node:test';
import assert from 'node:assert/strict';
import {cropTopFor,coverHtml,H,H45} from '../scripts/cover.mjs';

const range=(a,b)=>Array.from({length:b-a},(_,i)=>a+i);

test('the 4:5 crop centres picture and headline when they fit', ()=>{
  const top=cropTopFor(range(281,1420));
  assert.equal(top,281-Math.floor((H45-(1420-281))/2));
  assert.ok(top<=281&&top+H45>=1420);
});

test('a tall picture keeps the headline and wordmark in the 4:5 crop', ()=>{
  const top=cropTopFor(range(60,1420));
  assert.ok(top+H45>=1420);
  assert.ok(top>=0&&top<=H-H45);
});

test('an empty frame falls back to the centre crop', ()=>{
  assert.equal(cropTopFor([]),Math.round((H-H45)/2));
});

test('the cover headline is escaped and keeps explicit line breaks', ()=>{
  const html=coverHtml({headline:'Scam the bot.\\nFeed <the> bank.',frame:'f.png',font:'f.woff2'});
  assert.match(html,/<h1>Scam the bot\.<br>Feed &lt;the&gt; bank\.<\/h1>/);
});
