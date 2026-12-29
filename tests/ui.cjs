// Run from the repository root with node --test tests/ui.cjs
const {test} = require('node:test');
const assert = require('node:assert/strict');
const html = require('node:fs').readFileSync('traceforge.html','utf8');
const nodes = {};
for (const [,id] of html.matchAll(/id="([^"]+)"/g)) {
  nodes[id] = {
    events: {},
    addEventListener(name, fn) { (this.events[name] ??= []).push(fn); },
    setAttribute(key, value) { this[key] = value; }
  };
}
Object.entries({current:2,rise:10,copper:35,length:50,width:1})
  .forEach(([id,value]) => nodes[id].value = value);
let csv, downloads = 0;
const document = {
  getElementById: id => nodes[id],
  createElement: () => ({click(){ downloads++; }})
};
require('node:vm').runInNewContext(html.split('<script>')[1].split('</script>')[0], {
  document, Blob, URL: {createObjectURL(blob){csv = blob;return 'test';}, revokeObjectURL(){}}
});
function input(id,value) {
  nodes[id].value = value;
  nodes[id].events.input.forEach(fn => fn());
}
test('default sizing and recovery after rejected exports', () => {
  assert.equal(nodes.ew.textContent,'0.781 mm');
  for (const bad of ['',-1,1e300]) {
    input('current',bad);
    assert.equal(nodes.iw.textContent,'—');
    assert.equal(nodes.export.disabled,true);
    nodes.export.events.click[0]();
    assert.equal(downloads,0);
  }
  input('current',2);
  assert.equal(nodes.iw.textContent,'2.033 mm');
  assert.equal(nodes.export.disabled,false);
});
test('inverse width and invalid geometry', () => {
  input('width',.781);
  const parts = nodes.capacity.textContent.split(' ');
  assert.ok(Math.abs(Number(parts[1])-2)<.002);
  assert.ok(Math.abs(Number(parts[5])-1)<.001);
  input('width',0);
  assert.match(nodes.capacity.textContent,/positive/);
  input('width',1);
});
test('export contains both layers and cross-section', async () => {
  nodes.export.events.click[0]();
  const rows = (await csv.text()).split('\n');
  assert.equal(rows.length,3);
  assert.equal(rows[0],'layer,width_mm,drop_mV,loss_mW,area_mil2,resistance_mohm');
  assert.equal(rows[2].split(',')[0],'internal');
  assert.ok(Math.abs(Number(rows[1].split(',')[4]) - .781/.0254*35/25.4)<.05);
});
