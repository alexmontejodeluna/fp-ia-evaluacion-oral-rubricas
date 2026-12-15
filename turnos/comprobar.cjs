// Alejandro Montejo de Luna · Prueba de la lógica del HTML sin librerías externas.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname, '../docs/index.html'), 'utf8');
const nodes = {};
const document = { getElementById(id) {
  assert(html.includes('id="' + id + '"'));
  return nodes[id] ??= {add() {}};
}};
const ctx = vm.createContext({document, window: {addEventListener() {}}, Option: class {}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0], ctx);
let n = 0;
for (let d=45; d<=60; d++) for (let s=0; s<=10; s++)
for (let g=0; g<=2; g++) for (let k=0; k<=6; k++) {
  nodes.setup.value=s; nodes.duration.value=d;
  nodes.known.value=k; nodes.gap.value=g; nodes.known.onchange();
  const rows = vm.runInContext('csvRows.slice(1)', ctx);
  assert.equal(rows.length, 36);
  let end=0, p=0, defenses=0, reviews=0;
  const labels = new Set();
  for (const [cl, id, start, done, finish] of rows) {
    if (cl !== p) { assert.equal(cl, p+1); p=cl; end=s; }
    assert.equal(start,end);
    assert.equal(done-start, id.startsWith('D') ? 3 : 8);
    assert.equal(finish, done+g);
    assert(finish<=d);
    if (id.startsWith('D')) defenses++;
    else { reviews++; assert(cl>2); if (defenses<30) assert(reviews<=k); }
    end=finish;
    labels.add(id);
  }
  assert.equal(defenses,30);
  assert.equal(reviews,6);
  assert.equal(labels.size,36);
  n++;
}
assert.equal(n,3696);
console.log(n, 'configuraciones verificadas');
