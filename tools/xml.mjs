// Just enough XML for Doxygen's output: elements, attributes and text.
const NAMED = { lt: '<', gt: '>', amp: '&', quot: '"', apos: "'" }, plain = (s) => s.replace(/&(#x?[\da-f]+|\w+);/gi, (all, n) => n[0] === '#' ? String.fromCodePoint(n[1] === 'x' ? parseInt(n.slice(2), 16) : +n.slice(1)) : NAMED[n] ?? all);
class Element {
  constructor(name, at) { this.name = name; this.at = at; this.kids = []; }
  children(name) { return this.kids.filter(k => k.name === name); }
  one(name) { return this.kids.find(k => k.name === name); }
  all(name) { return this.kids.flatMap(k => typeof k === 'string' ? [] : [...(k.name === name ? [k] : []), ...k.all(name)]); }
}
export function parse(source) {
  const root = new Element('', {}), open = [root];
  for (const [, comment, close, name, attributes, empty, words] of source.matchAll(/(<\?[\s\S]*?\?>|<!--[\s\S]*?-->|<!\w[^>]*>)|<(\/?)([\w:-]+)((?:\s+[\w:-]+="[^"]*")*)\s*(\/?)>|([^<]+)/g)) {
    if (comment) continue; const here = open.at(-1);
    if (words !== undefined) here.kids.push(plain(words)); else if (close) open.pop(); else { const e = new Element(name, Object.fromEntries([...attributes.matchAll(/([\w:-]+)="([^"]*)"/g)].map(([, k, v]) => [k, plain(v)]))); here.kids.push(e); if (!empty) open.push(e); }
  }
  return root;
}
export const text = (n) => !n ? '' : typeof n === 'string' ? n : n.name === 'linebreak' ? '\n' : n.name === 'sp' || n.name === 'nonbreakablespace' ? ' ' : n.kids.map(text).join('');
