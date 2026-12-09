function escapeICS4710(s){return String(s).replace(/\\/g,'\\\\').replace(/\r\n|\r|\n/g,'\\n').replace(/;/g,'\\;').replace(/,/g,'\\,')}
function foldICS4710(s){let out=[],line='',bytes=0;for(let c of s){let n=new TextEncoder().encode(c).length;if(bytes+n>75){out.push(line);line=' ';bytes=1}line+=c;bytes+=n}out.push(line);return out.join('\r\n')}
function serializeICS4710(lines){return lines.map(foldICS4710).join('\r\n')+'\r\n'}
function leadICS4710(n){if(!Number.isInteger(n)||n<1||n>10080)throw Error('၁ မှ ၁၀၀၈၀ မိနစ်အတွင်း ထည့်ပါ');return n}

const assert=require('node:assert/strict');
assert.equal(escapeICS4710('a,b;c\\d\ne'),'a\\,b\\;c\\\\d\\ne');
for(const x of ['a'.repeat(200),'မြန်မာစာ'.repeat(40),'😀'.repeat(40)]){let y=foldICS4710(x);assert.equal(y.replace(/\r\n /g,''),x);assert(y.split('\r\n').every(l=>Buffer.byteLength(l)<=75));}
for(const x of [0,-1,1.5,10081,NaN])assert.throws(()=>leadICS4710(x));
assert.equal(leadICS4710(1),1);assert.equal(leadICS4710(10080),10080);assert.equal(serializeICS4710(['BEGIN:VCALENDAR','END:VCALENDAR']),'BEGIN:VCALENDAR\r\nEND:VCALENDAR\r\n');console.log('12 assertion groups passed');
