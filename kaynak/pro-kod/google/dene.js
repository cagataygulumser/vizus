/* kod-gonder.gs'yi sahte Google hizmetleriyle dener: node kaynak/pro-kod/google/dene.js (hiçbir yere ileti gitmez) */
const fs = require('fs'), vm = require('vm'), assert = require('assert');
function Sayfa(r, form) { this.r = r; this.f = form; }
Sayfa.prototype = {
  getFormUrl() { return this.f ? 'x' : null; }, getLastRow() { return this.r.length; }, appendRow(x) { this.r.push(x); }, deleteRow(i) { this.r.splice(i - 1, 1); },
  getRange(a, b, n = 1, m = 1) { const r = this.r; return {
    getValues: () => Array.from({ length: n }, (_, i) => Array.from({ length: m }, (_, j) => { const v = (r[a - 1 + i] || [])[b - 1 + j]; return v === undefined ? '' : v; })),
    getValue() { return this.getValues()[0][0]; }, setValues: v => v.forEach((x, i) => x.forEach((y, j) => { r[a - 1 + i][b - 1 + j] = y; })),
    setValue(y) { r[a - 1][b - 1] = y; }, clearContent: () => { for (let j = 0; j < m; j++) r[a - 1][b - 1 + j] = ''; } }; } };
const G = 864e5, z = g => new Date(Date.now() - g * G), O = { form: 'f', tablo: 't', gonder: '0' }, giden = [], cop = [], silinen = []; let bozuk = '';
const s = new Sayfa([['Zaman', 'E-posta', 'Meslek', 'İzin', 'Ad', 'Dil', 'Kanal']], 1), on = new Sayfa([['b']], 0);
const c = vm.createContext({ console, PropertiesService: { getScriptProperties: () => ({ getProperty: k => O[k], setProperty: (k, v) => { O[k] = v; } }) },
  LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock() {} }) }, SpreadsheetApp: { flush() {}, openById: () => ({ getSheets: () => [on, s], getSheetByName: () => on }) },
  Utilities: { Charset: {}, base64Encode: x => Buffer.from(x).toString('base64'), base64EncodeWebSafe: x => Buffer.from(x).toString('base64url') },
  Gmail: { Users: { Messages: { send(m) { if (bozuk) throw new Error(bozuk); const h = Buffer.from(m.raw, 'base64url').toString(), [b, g] = h.split('\r\n\r\n'); giden.push({ kime: /^To: (.*)$/m.exec(b)[1].trim(), konu: Buffer.from(/B\?(.*)\?=/.exec(b)[1], 'base64').toString(), g: Buffer.from(g, 'base64').toString() }); return { id: giden.length }; }, trash: (_, i) => cop.push(i) } } },
  FormApp: { openById: () => ({ getResponses: () => [z(40), z(3)].map((t, i) => ({ getTimestamp: () => t, getId: () => i })), deleteResponse: i => silinen.push(i) }) } });
vm.runInContext(fs.readFileSync(__dirname + '/kod-gonder.gs', 'utf8'), c);
const I = 'Evet: onay metni', ek = (...x) => s.r.push([new Date(), ...x]), d = i => s.r[i][7];
ek('A@b.com', 'Optisyen', 'Hayır', '', 'tr', 'site'); c.isle(); assert.equal(giden.length, 0, 'kapalıyken göndermez');
c.ac(); assert.equal(giden.length, 1); assert.equal(giden[0].kime, 'a@b.com'); assert.equal(giden[0].konu, '7 günlük PRO kodunuz | Vizus'); assert(!/onayı/.test(giden[0].g) && /VIZUS7/.test(giden[0].g)); assert.deepEqual(cop, [1]);
c.isle(); assert.equal(giden.length, 1, 'iki kez gitmez');
ek('a@b.com', 'Optisyen', 'Hayır', '', 'tr', 'site'); c.isle(); assert.equal(d(2), 'tekrar');
ek('a@b.com', 'Optisyen', I, 'Ayşe Örnek', 'tr', 'site'); c.isle(); assert.equal(giden.length, 2, 'yeni onayın bilgisi gider'); assert(/onayı/.test(giden[1].g)); assert.equal(on.r.length, 2);
ek('c@d.de', 'Öğrenci', I, '', 'de', 'reels'); c.isle(); assert.equal(on.r.length, 3); assert(/lang="de"/.test(giden[2].g));
ek('e@f.com', 'Öğrenci', I, 'Tek', 'tr', 'site'); c.isle(); assert.equal(on.r.length, 3, 'adsız Türkçe onay kaydedilmez'); assert(!/onayı/.test(giden[3].g));
ek('kötü,a@b.com', 'Öğrenci', 'Hayır', '', 'tr', 'site'); ek('x@y.com\r\nBcc: q@w.com', 'Öğrenci', 'Hayır', '', 'tr', 'site'); c.isle(); assert.equal(d(6), 'geçersiz adres'); assert.equal(d(7), 'geçersiz adres'); assert.equal(giden.length, 4);
ek('g@h.com', '=IMPORTXML("x")', I, 'A B', 'xx', '=1'); c.isle(); assert(/lang="en"/.test(giden[4].g)); assert.equal(on.r[3][3], `'=IMPORTXML("x")`);
bozuk = 'User-rate limit exceeded'; ek('i@j.com', 'Öğrenci', 'Hayır', '', 'en', 'site'); c.isle(); assert.equal(d(9), '', 'sınırda bekler'); bozuk = ''; c.isle(); assert.equal(d(9), 'gönderildi');
for (let i = 0; i < 250; i++) ek(`k${i}@l.com`, 'Öğrenci', 'Hayır', '', 'en', 'site'); c.isle(); assert.equal(giden.length, 200, 'günde en çok 200');
s.r[1][0] = z(30); const n = s.r.length; c.temizle(); assert.equal(s.r.length, n - 1); assert.deepEqual(silinen, [0]); assert.equal(on.r.length, 4);
console.log('betik denemeleri geçti:', giden.length, 'sahte ileti');
