// Exercise the actual startup form with LuCI form and RPC stubs.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

for (const name of ['frpc', 'frps']) {
  const app = 'luci-app-' + name;
  const file = app + '/htdocs/luci-static/resources/view/' + name + '.js';
  const source = fs.readFileSync(file, 'utf8');
  const fields = {};
  const section = { option(type, key) { return fields[key] = {}; } };
  const context = { section, form: { Flag: 'Flag' }, widgets: {}, rpc: { declare() {} },
    view: { extend() {} }, _: s => s };
  assert.ok(source.includes('defOpts(s, startupConf);'));
  vm.runInNewContext(`String.prototype.format = function() { return String(this); };
    (function() { ${source.replace('return view.extend({', 'defOpts(section, startupConf); return view.extend({')} })()`,
    context, { filename: file, timeout: 2000 });
  const flag = fields.enabled;
  assert.equal(flag.default, '1'); // legacy init without enabled
  assert.equal(flag.enabled, '1');
  assert.equal(flag.disabled, '0');
  assert.equal(flag.rmempty, false);
  flag.write = (id, value) => [id, value];
  assert.deepEqual(flag.remove('service'), ['service', '0']);
  const acl = JSON.parse(fs.readFileSync(app + '/root/usr/share/rpcd/acl.d/' + app + '.json'));
  assert.deepEqual(acl[app].write.uci, [name]);
  console.log(name + ' LuCI switch and UCI access passed');
}
