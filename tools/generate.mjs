// Makes docs/api from the comments in the library's headers. Needs Node 22, git and Docker. See "Regenerate" in README.md.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { writeReleases } from './releases.mjs';
import { parse, text } from './xml.mjs';

const root = fileURLToPath(new URL('..', import.meta.url)), cache = join(root, '.cache'), config = JSON.parse(readFileSync(join(root, 'library.json')));
const run = (cmd, args, more = {}) => execFileSync(cmd, args, { maxBuffer: 1 << 28, stdio: ['pipe', 'pipe', 'inherit'], ...more }).toString().trim();
const PLATFORMS = { gc: 'HW_DOL', wii: 'HW_RVL' };

/** The library's source, at the commit in library.json. */
function checkout(lib) {
  const dir = join(cache, lib.name); mkdirSync(cache, { recursive: true });
  if (!existsSync(join(dir, '.git'))) run('git', ['clone', '--quiet', '--filter=blob:none', '--no-checkout', lib.repo, dir]);
  try { run('git', ['-C', dir, 'cat-file', '-e', `${lib.commit}^{commit}`], { stdio: 'ignore' }); } catch { run('git', ['-C', dir, 'fetch', '--quiet', '--tags', 'origin']); }
  run('git', ['-C', dir, 'checkout', '--quiet', '--detach', lib.commit]);
}

/** Doxygen reads the headers twice, as a GameCube program sees them and as a Wii program does. */
function doxygen(lib) {
  const settings = (hw, out) => [`INPUT=/w/${lib.name}/${lib.headers}`, `STRIP_FROM_PATH=/w/${lib.name}/${lib.headers}`, `OUTPUT_DIRECTORY=${out}`, `PREDEFINED=${hw} GEKKO __extension__= __attribute__(x)= ATTRIBUTE_ALIGN(x)= ATTRIBUTE_PACKED= "MK_INLINE=static inline"`, 'RECURSIVE=YES', 'FILE_PATTERNS=*.h', 'EXCLUDE_PATTERNS=*/lwip/* */netif/*', 'MARKDOWN_SUPPORT=NO', 'GENERATE_HTML=NO', 'GENERATE_LATEX=NO', 'GENERATE_XML=YES', 'XML_PROGRAMLISTING=NO', 'EXTRACT_ALL=YES', 'EXTRACT_STATIC=YES', 'OPTIMIZE_OUTPUT_FOR_C=YES', 'MACRO_EXPANSION=YES', 'EXPAND_ONLY_PREDEF=YES', 'QUIET=YES', 'WARNINGS=NO', 'WARN_IF_DOC_ERROR=NO', 'HAVE_DOT=NO'].join('\n');
  for (const [id, hw] of Object.entries(PLATFORMS)) { const out = `xml/${lib.name}-${id}`; rmSync(join(cache, out), { recursive: true, force: true }); mkdirSync(join(cache, out), { recursive: true }); execFileSync('docker', ['run', '--rm', '-i', '-v', `${cache}:/w`, 'docs-libogc-doxygen', 'doxygen', '-'], { input: settings(hw, `/w/${out}`), stdio: ['pipe', 'ignore', 'ignore'] }); }
}

const squash = (s) => s.replace(/\s+/g, ' ').trim();
/** Everything in one library's headers, by name, with the platforms that have it. */
function read(lib) {
  // Structures are shown as they are in the header, without the comments: Doxygen's own list loses the unions inside them.
  const sources = new Map(), written = ({ bodyfile, bodystart, bodyend }) => { if (!bodyfile || +bodyend < +bodystart) return null; if (!sources.has(bodyfile)) sources.set(bodyfile, readFileSync(join(cache, lib.name, lib.headers, bodyfile), 'utf8').split('\n'));
    const body = sources.get(bodyfile).slice(bodystart - 1, +bodyend).join('\n').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*/g, '').replace(/\r|ATTRIBUTE_PACKED|__attribute__\s*\(\(\w+\)\)/g, '').split('\n').map(l => l.trimEnd().replace(/\t+(?=[^\t])/g, (t, at) => at ? ' ' : '    '.repeat(t.length)).replace(/(\S) {2,}/g, '$1 ').replace(/ +;$/, ';')).filter(l => l.trim()); return /^\s*(typedef\s+)?(struct|union)\b/.test(body[0] || '') && /}/.test(body.at(-1)) ? body.join('\n') : null; };
  const things = new Map(), byId = new Map(), files = new Map();
  for (const platform of Object.keys(PLATFORMS)) {
    const dir = join(cache, `xml/${lib.name}-${platform}/xml`);
    for (const f of readdirSync(dir).filter(f => f.endsWith('.xml') && !/^(index|dir_|Doxyfile)/.test(f))) for (const c of parse(readFileSync(join(dir, f), 'utf8')).all('compounddef')) {
      const kind = c.at.kind, place = c.one('location'), add = (key, thing) => { const old = things.get(key); if (old) old.on.add(platform); else things.set(key, { ...thing, on: new Set([platform]) }); byId.set(thing.id, things.get(key)); };
      if (kind === 'file') { const path = place.at.file; if (!files.has(path)) files.set(path, { path, brief: c.one('briefdescription'), detail: c.one('detaileddescription') }); }
      const group = kind === 'group' ? { id: c.at.id, title: squash(text(c.one('title'))), detail: c.one('detaileddescription'), brief: c.one('briefdescription') } : null; if (group) byId.set(group.id, group);
      if (kind === 'struct' || kind === 'union') { const name = text(c.one('compoundname')), fields = c.children('sectiondef').flatMap(s => s.children('memberdef')).map(m => ({ name: text(m.one('name')), type: squash(text(m.one('type'))), args: squash(text(m.one('argsstring') || '')), doc: [m.one('briefdescription'), m.one('detaileddescription')], line: +m.one('location').at.line })).sort((a, b) => a.line - b.line);
        add(`type ${name}`, { id: c.at.id, kind, name, source: written(place.at),  file: place.at.file, line: +place.at.line, fields, brief: c.one('briefdescription'), detail: c.one('detaileddescription') }); continue; }
      for (const m of c.children('sectiondef').flatMap(s => s.children('memberdef'))) {
        const at = m.one('location').at, kind = m.at.kind, bare = text(m.one('name')), unnamed = kind === 'enum' && /^(@|$)/.test(bare), name = unnamed ? `${text(m.one('enumvalue').one('name'))} and others` : bare, params = m.children('param').map(p => ({ type: squash(text(p.one('type') || '')), name: text(p.one('declname') || p.one('defname') || ''), array: text(p.one('array') || '') }));
        if (kind === 'define' && /^_{0,2}\w+_H_{0,2}$/.test(name) && !text(m.one('initializer') || '')) continue; // an include guard
        const shown = /^(define|enum)$/.test(kind) || !group ? group : null, space = { function: 'function', define: m.children('param').length ? 'function' : 'constant', enum: 'enum', typedef: 'typedef', variable: 'variable' }[kind];
        add(`${space} ${name}`, { id: m.at.id, unnamed, kind: kind === 'define' && params.length ? 'macro' : kind, name, file: at.file, line: +at.line, group: shown, params, type: squash(text(m.one('type') || '')), args: squash(text(m.one('argsstring') || '')), definition: squash(text(m.one('definition') || '')), value: text(m.one('initializer') || '').replace(/\s*\\\n\s*/g, '\n').trim(), values: m.children('enumvalue').map(v => ({ name: text(v.one('name')), value: squash(text(v.one('initializer') || '')).replace(/^=\s*/, ''), doc: [v.one('briefdescription'), v.one('detaileddescription')] })), static: m.at.static === 'yes', brief: m.one('briefdescription'), detail: m.one('detaileddescription') });
      }
    }
  }
  // `typedef struct _x { … } x;` is one thing with the name people use.
  for (const [key, t] of things) if (t.kind === 'typedef') { const of = things.get(`type ${t.type.replace(/^(struct|union) /, '')}`); if (of && !t.args && (!of.alias || of.alias === t.name)) { of.alias = t.name; if (!documented(of) && documented(t)) { of.brief = t.brief; of.detail = t.detail; } byId.set(t.id, of); things.delete(key); } }
  // A comment such as "\\struct guVector" makes an empty structure of that name. Its text belongs to the real one.
  for (const [key, t] of things) if (/struct|union/.test(t.kind) && !t.fields.length && !t.source) { const real = [...things.values()].find(o => o !== t && o.fields && (o.alias === t.name)); if (real) { if (!documented(real)) { real.brief = t.brief; real.detail = t.detail; } byId.set(t.id, real); things.delete(key); } }
  for (const t of things.values()) t.within = things;
  return { files, things, byId };
}
const documented = (t) => !!squash(text(t.brief || '') + text(t.detail || ''));
const nameOf = (t) => t.alias || t.name;
/** The number a constant stands for, if it is only numbers, operators and other such constants: (1<<4) and 0x10 are the same. */
function numberOf(value, things, depth = 0) {
  if (depth > 8 || !value) return null; let known = true;
  const sum = value.replace(/\b([A-Za-z_]\w*)\((\w+)\)/g, (all, n, arg) => { const m = things.get(`function ${n}`); return m?.kind === 'macro' && m.params.length === 1 ? `(${m.value.replace(new RegExp(`\\b${m.params[0].name}\\b`, 'g'), arg)})` : all; }).replace(/\b(0x[\da-f]+|\d+)[ul]+\b/gi, '$1').replace(/\((?:u8|u16|u32|s8|s16|s32|int)\)/g, '').replace(/\b[A-Za-z_]\w*\b/g, (n) => { const v = numberOf(things.get(`constant ${n}`)?.value, things, depth + 1); if (v === null) known = false; return `(${v})`; });
  if (!known || !/^[\s\da-fx()<>|&~+*-]+$/i.test(sum)) return null; try { return String(BigInt.asUintN(32, eval(sum.replace(/0x[\da-f]+|\d+/gi, '$&n')))); } catch { return null; }
}
const plainType = (s) => s.replace(/\bstruct |\bunion |\bextern |\bstatic |\binline /g, '').replace(/\s*\*\s*/g, '*').replace(/\s*,\s*/g, ',').trim();
const SCALAR = /^const (?=(char|int|bool|unsigned|[us](8|16|32|64)|f32|f64)$)/;
const fields = (t) => (t.source ? t.source.replace(/^[^{]*/, '').replace(/}[^}]*$/, '') : t.fields.map(f => plainType(f.type) + ' ' + f.name + f.args).join(';')).replace(/\[(\w+)\]/g, (all, n) => `[${numberOf(n, t.within) ?? n}]`).replace(/\s+/g, ' ').replace(/ ?([;,{}[\]*:]) ?/g, '$1');
const unnamed = (args) => args.replace(/([\w*]\s*[\s*])\w+(?=\s*(,|\)$))/g, '$1').replace(/\s+/g, '');
const shape = (t) => ({ function: () => plainType(t.type) + '(' + t.params.map(p => plainType(p.type).replace(SCALAR, '').replace(/^(\w+) const\*const$/, 'const $1*') + p.array).join() + ')', macro: () => 'macro(' + t.params.length + ')', define: () => numberOf(t.value, t.within) ?? squash(t.value).replace(/\s/g, ''), struct: () => fields(t), union: () => fields(t), enum: () => t.values.map(v => v.name + v.value).join(), typedef: () => plainType(t.type) + unnamed(t.args), variable: () => plainType(t.type) + t.args })[t.kind]();
const signature = (t) => { const line = oneLine(t), at = line.indexOf('('); return t.kind === 'macro' || line.length < 78 || /\(.*\(/.test(line) ? line : `${line.slice(0, at + 1)}\n    ${line.slice(at + 1, -2).split(', ').join(',\n    ')}\n);`; };
const oneLine = (t) => t.kind === 'macro' ? `#define ${t.name}(${t.params.map(p => p.name).join(', ')})${t.value && t.value.length < 100 && !t.value.includes('\n') ? ` ${t.value}` : ''}` : `${t.type.replace(/^static inline /, '')}${t.type.endsWith('*') ? '' : ' '}${t.name}(${t.params.map(p => p.type === 'void' && !p.name ? 'void' : /\(\*\s*\)?$/.test(p.type) ? p.type + p.name + p.array : `${p.type}${p.name && !p.type.endsWith('*') ? ' ' : ''}${p.name}${p.array}`).join(', ') || 'void'});`.replace(/\( (\*)/g, '($1');

// Pages.
const lib = config, all = [lib, ...(lib.compare ? [lib.compare] : [])];
if (!process.argv.includes('--again')) { run('docker', ['build', '-q', '-t', 'docs-libogc-doxygen', join(root, 'tools')]); for (const l of all) { checkout(l); doxygen(l); } } // --again: the same Doxygen output, new pages
const mine = read(lib), other = lib.compare ? read(lib.compare) : null, pageOf = (file) => file.replace(/^ogc\//, '').replace(/\.h$/, '').replaceAll('/', '-');
const kept = [...mine.things.values()].filter(t => !t.name.startsWith('@') && (documented(t) || !(t.kind === 'define' && !t.value))).sort((a, b) => a.line - b.line), byFile = Map.groupBy(kept, t => t.file), names = Map.groupBy(kept, nameOf);
const slug = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, '').trim().replace(/\s+/g, '-');
const anchor = (t) => t.title ? slug(t.title) : t.kind === 'define' ? slug(t.group?.title || 'Other constants') : t.kind === 'variable' ? 'variables' : slug(nameOf(t));
const groupFile = new Map(kept.filter(t => t.group && t.kind === 'define').map(t => [t.group.id, t.file])), groupFirst = new Map(kept.filter(t => t.group).reverse().map(t => [t.group.id, t]));
const linkTo = (t, here) => { if (t.title && !groupFile.has(t.id)) { t = groupFirst.get(t.id); if (!t) return null; } /* a group with no constants: its first function */ const file = t.title ? groupFile.get(t.id) : byFile.get(t.file)?.includes(t) && t.file; if (!file) return null; const page = t.kind === 'define' || t.title ? constantsPage(file) : pageOf(file); return `${page === here ? '' : page + '.md'}#${anchor(t)}`; };
const isBig = (file) => { const list = byFile.get(file) || []; return list.filter(t => t.kind === 'define').length > 150 && list.some(t => t.kind === 'function'); }, constantsPage = (file) => pageOf(file) + (isBig(file) ? '-constants' : '');
const esc = (s) => s.replace(/[\\`*<>[\]|]/g, '\\$&').replaceAll('\\](', '\\]\\(').replace(/(^|[^\w])_|_(?=$|[^\w])/g, m => m.replace('_', '\\_')), cell = (s) => squash(s.replace(/\n+/g, ' ')), code = (s) => { s = squash(s); return s.includes('`') ? s : `\`${s.replaceAll('|', '\\|')}\``; };

/** One Doxygen description as Markdown. Parameters and results come out on their own. */
function markdown(nodes, here) {
  const found = { params: [], returns: '', body: '' };
  const inline = (n) => { if (typeof n === 'string') return esc(n.replace(/\s+/g, ' ')); const inner = () => n.kids.map(inline).join('');
    switch (n.name) {
      case 'ref': { const words = squash(text(n)), t = mine.byId.get(n.at.refid), to = t && linkTo(t, here); return to ? `[${/^[\w()]+$/.test(words) && /[_A-Z0-9(]/.test(words) ? code(words) : esc(words)}](${to})` : /_|\(/.test(words) ? code(words) : esc(words); }
      case 'computeroutput': return n.all('ref').length ? inner() : code(text(n));
      case 'emphasis': { const s = squash(text(n)); return s ? `*${esc(s)}*` : ''; } case 'bold': { const s = squash(text(n)); return s ? `**${esc(s)}**` : ''; }
      case 'linebreak': return '\n'; case 'nonbreakablespace': case 'sp': return ' '; case 'ndash': return '–'; case 'mdash': return '—'; case 'ulink': return `[${inner()}](${n.at.url})`; case 'anchor': return ''; default: return inner(); } };
  const BLOCKS = new Set(['parameterlist', 'simplesect', 'itemizedlist', 'orderedlist', 'programlisting', 'verbatim', 'para', 'variablelist', 'xrefsect', 'table', 'sect1', 'sect2']);
  const block = (n) => { const kids = () => blocks(n.kids);
    switch (n.name) {
      case 'parameterlist': for (const item of n.children('parameteritem')) for (const p of item.all('parametername')) found.params.push({ name: squash(text(p)).replace(/\[.*$/, ''), out: /out/.test(p.at.direction || ''), doc: cell(blocks(item.one('parameterdescription').kids)) }); return '';
      case 'simplesect': { const body = blocks(n.kids.filter(k => k.name !== 'title')); if (n.at.kind === 'return') { found.returns += (found.returns ? ' ' : '') + cell(body); return ''; } const kind = { note: 'NOTE', remark: 'NOTE', warning: 'WARNING', attention: 'WARNING' }[n.at.kind]; if (kind) return `> [!${kind}]\n> ${body.replace(/\n/g, '\n> ')}`; if (n.at.kind === 'see') return `See also: ${cell(body)}`; const title = n.one('title'); return (title ? `**${esc(squash(text(title)))}** ` : '') + body; }
      case 'itemizedlist': case 'orderedlist': return n.children('listitem').map(i => `- ${blocks(i.kids).replace(/\n+/g, '\n  ')}`).join('\n');
      case 'variablelist': return n.kids.filter(k => k.name).map(k => k.name === 'varlistentry' ? `- **${cell(blocks(k.kids))}**` : `  ${cell(blocks(k.kids))}`).join('\n');
      case 'xrefsect': return `> [!WARNING]\n> ${n.kids.map(k => typeof k === 'string' ? '' : k.name === 'xreftitle' ? esc(squash(text(k))) + ':' : cell(blocks(k.kids))).filter(Boolean).join(' ')}`;
      case 'programlisting': return '```c\n' + n.all('codeline').map(l => text(l)).join('\n') + '\n```'; case 'verbatim': return '```text\n' + text(n).replace(/^\n|\s+$/g, '') + '\n```'; default: return kids(); } };
  const blocks = (kids) => { const out = []; let line = ''; const flush = () => { const s = line.split('\n').map(squash).join('\n').replace(/\n{2,}/g, '\n\n').replace(/([^\n])\n(?=[^\n])/g, (_, c) => `${c} `).trim(); if (s) out.push(s.replace(/^([#+-]|\d+\.)(?=\s)/gm, '\\$1')); line = ''; }; for (const k of kids) if (k.name && BLOCKS.has(k.name)) { flush(); const b = block(k); if (b) out.push(b); } else line += inline(k); flush(); return out.join('\n\n'); };
  found.body = nodes.filter(Boolean).map(n => blocks(n.kids)).filter(Boolean).join('\n\n'); return found;
}
const docCell = (doc, here) => cell(markdown(doc, here).body);
const table = (heads, rows) => { const use = heads.map((_, i) => i === 0 || rows.some(r => r[i])); return [heads, heads.map(() => '---'), ...rows].map(r => `| ${r.filter((_, i) => use[i]).join(' | ')} |`).join('\n'); };

// Our own words, for what the headers leave out: written/<page>.md, with a ### heading for each name.
const written = new Map(), used = new Set(); if (existsSync(join(root, 'written'))) for (const f of readdirSync(join(root, 'written')).filter(f => f.endsWith('.md'))) { const [intro, ...parts] = readFileSync(join(root, 'written', f), 'utf8').split(/^### /m); if (intro.trim()) written.set(`${f} intro`, intro.trim()); for (const p of parts) { const [name] = p.split('\n', 1); written.set(name.trim(), p.slice(name.length).trim()); } }

// What is different from the other library.
const SPACE = { function: 'function', macro: 'function', define: 'constant', enum: 'enum', typedef: 'typedef', variable: 'variable', struct: 'type', union: 'type' };
const theirs = other && new Map([...other.things.values()].flatMap(t => [[`${SPACE[t.kind]} ${t.name}`, t], ...(t.alias ? [[`${SPACE[t.kind]} ${t.alias}`, t]] : [])]));
const inTheirs = (t) => theirs.get(`${SPACE[t.kind]} ${nameOf(t)}`) || theirs.get(`${SPACE[t.kind]} ${t.name}`);
const state = (t) => { if (!other) return null; const o = inTheirs(t); if (!o) return { kind: 'new' }; return shape(o) === shape(t) ? null : { kind: 'changed', from: o }; };
const only = (t) => t.on.size === 2 ? '' : t.on.has('gc') ? 'GameCube only' : 'Wii only';
const badges = (t) => [state(t)?.kind === 'new' && `New in ${lib.name}`, state(t)?.kind === 'changed' && `Changed from ${lib.compare.name}`, only(t)].filter(Boolean).map(b => `**${b}**`).join(' · ');
const structCode = (t) => t.source ? t.source + (/;\s*$/.test(t.source) ? '' : ';') + (t.alias && !new RegExp(`}[^}]*\\b${t.alias}\\b[^}]*$`).test(t.source) ? `\ntypedef ${t.kind} ${t.name} ${t.alias};` : '') : `${t.alias && t.alias !== t.name ? `typedef ${t.kind} ${t.name.startsWith('@') ? '' : t.name + ' '}` : `${t.kind} ${t.name} `}{\n${t.fields.map(f => `    ${/\(\*$/.test(f.type) ? f.type + f.name : `${f.type}${f.type.endsWith('*') ? '' : ' '}${f.name}`}${f.args};`).join('\n')}\n}${t.alias && t.alias !== t.name ? ' ' + t.alias : ''};`;

const count = { functions: 0, documented: 0, written: 0, new: 0, changed: 0 }, pages = [], differences = [];
function entry(t, here) {
  const d = markdown([t.brief, t.detail], here), s = state(t), own = written.get(nameOf(t)), isCall = t.kind === 'function' || t.kind === 'macro', out = [`### ${nameOf(t)}`]; if (own) used.add(nameOf(t));
  if (own && documented(t)) throw new Error(`${nameOf(t)} is described in the headers now. Take it out of written/.`);
  if (isCall) { count.functions++; if (documented(t)) count.documented++; else if (own) count.written++; }
  if (badges(t)) out.push(badges(t));
  const show = (t) => '```c\n' + (isCall ? signature(t) : t.kind === 'typedef' ? `${/^typedef/.test(t.definition) ? '' : 'typedef '}${t.definition};` : t.kind === 'enum' ? `enum ${t.unnamed ? '' : t.name + ' '}{\n${t.values.map(v => `    ${v.name}${v.value ? ` = ${v.value}` : ''},`).join('\n')}\n};` : structCode(t)) + '\n```'; out.push(show(t));
  if (s?.kind === 'changed') out.push(`In ${lib.compare.name}:\n\n${show(s.from)}`);
  if (d.body) out.push(d.body); if (own) out.push(own);
  if (isCall) { const rows = d.params.filter(p => p.name !== 'none' && p.doc).map(p => [code(p.name), (p.out ? '*Written to.* ' : '') + p.doc]); if (rows.length) out.push(table(['Parameter', 'Meaning'], rows)); }
  else { const told = new Map(d.params.map(p => [p.name, p.doc])), rows = (t.fields || t.values || []).map(f => [code(f.name), docCell(f.doc, here) || told.get(f.name) || '']).filter(r => r[1]); if (rows.length) out.push(table([t.fields ? 'Field' : 'Value', 'Meaning'], rows)); }
  if (d.returns && !/^(none|nothing|void)\.?$/i.test(d.returns)) out.push(`**Returns** ${d.returns}`);
  return out.join('\n\n');
}
function constants(list, here) {
  return [...Map.groupBy(list, t => t.group?.id || '')].sort(([a], [b]) => !a - !b).map(([id, items]) => { const g = items[0].group, about = g && markdown([g.brief, g.detail], here).body; return [`### ${g?.title || 'Other constants'}`, about, table(['Name', 'Value', 'Meaning', other ? 'Compared' : ''], items.map(t => { const s = state(t), value = squash(t.value); return [code(t.name), value.length > 90 ? code(value.slice(0, 87) + '…') : value ? code(value) : '', docCell([t.brief, t.detail], here), [s && (s.from ? `Was ${code(squash(s.from.value).slice(0, 60) || 'empty')}` : 'New'), only(t)].filter(Boolean).join(', ')]; }))].filter(Boolean).join('\n\n'); });
}
const api = join(root, 'docs/api'); rmSync(api, { recursive: true, force: true }); mkdirSync(api, { recursive: true });
const sourceOf = (file) => `${lib.repo}/${file ? 'blob' : 'tree'}/HEAD/${lib.headers}${file ? '/' + file : ''}`, save = (name, title, body, file) => { writeFileSync(join(api, `${name}.md`), `<!-- Made by tools/generate.mjs from ${sourceOf(file)} . Do not edit: change the headers, or written/. -->\n\n# ${title}\n\n${body}\n`); }; // the site's "Edit the source" goes to that address
for (const [file, list] of [...byFile].sort(([a], [b]) => a.localeCompare(b))) {
  const page = pageOf(file), f = mine.files.get(file), of = (...kinds) => list.filter(t => kinds.includes(t.kind)), defines = of('define'), big = isBig(file), about = markdown([f?.brief, f?.detail], page).body, states = list.map(t => [t, state(t)]), n = (k) => states.filter(([, s]) => s?.kind === k).length;
  const gone = other ? [...other.things.values()].filter(t => t.file === file && !t.name.startsWith('@') && !mine.things.has(`${SPACE[t.kind]} ${t.name}`) && !names.has(nameOf(t)) && !(t.kind === 'define' && !t.value)) : [];
  count.new += states.filter(([t, s]) => s?.kind === 'new' && /function|macro/.test(t.kind)).length; count.changed += states.filter(([t, s]) => s?.kind === 'changed' && /function|macro/.test(t.kind)).length;
  const wholeFileNew = other && !other.files.has(file), platform = list.every(t => only(t) === 'Wii only') ? 'Wii only' : '';
  const say = !other ? '' : wholeFileNew ? `**Compared with ${lib.compare.name}:** this header is not in ${lib.compare.name}.` : n('new') + n('changed') + gone.length ? `**Compared with ${lib.compare.name}:** ${[n('new') && `${n('new')} new`, n('changed') && `${n('changed')} changed`, gone.length && `${gone.length} [no longer there](#not-in-${lib.name})`].filter(Boolean).join(', ')}.` : `**Compared with ${lib.compare.name}:** no differences.`;
  const top = [`\`#include <${file}>\``, platform && `**${platform}**`, about, written.get(`${page}.md intro`), say, big && `The constants are on [their own page](${page}-constants.md).`], sections = [['Functions', of('function').map(t => entry(t, page))], ['Macros', of('macro').map(t => entry(t, page))], ['Structures', of('struct', 'union').map(t => entry(t, page))], ['Types', of('typedef', 'enum').map(t => entry(t, page))], ['Variables', of('variable').length ? [table(['Name', 'Type', 'Meaning', other ? 'Compared' : ''], of('variable').map(t => [code(t.name), code(`${t.type}${t.args}`.replace(/^extern /, '')), docCell([t.brief, t.detail], page), { new: 'New', changed: 'Changed' }[state(t)?.kind] || '']))] : []], ['Constants', big ? [] : constants(defines, page)]];
  if (gone.length) sections.push([`Not in ${lib.name}`, [`These are in ${lib.compare.name}'s \`${file}\`, but not in ${lib.name}.`, gone.sort((a, b) => a.line - b.line).map(t => `- ${code(nameOf(t) + (/function|macro/.test(t.kind) ? '()' : ''))}`).join('\n')]]);
  save(page, file, [...top, ...sections.filter(([, s]) => s.length).flatMap(([h, s]) => [`## ${h}`, ...s])].filter(Boolean).join('\n\n'), file); if (big) save(`${page}-constants`, `${file}: constants`, [`\`#include <${file}>\``, ...constants(defines, `${page}-constants`)].join('\n\n'), file);
  pages.push({ page, file, big, about: cell(markdown([f?.brief, f?.detail], 'README').body), functions: of('function', 'macro').length, documented: of('function', 'macro').filter(t => documented(t) || written.has(nameOf(t))).length }); differences.push({ page, file, wholeFileNew, fresh: states.filter(([, s]) => s?.kind === 'new').map(([t]) => t), changed: states.filter(([, s]) => s?.kind === 'changed'), gone });
}
for (const name of written.keys()) if (!used.has(name) && !name.endsWith(' intro')) throw new Error(`written/ describes ${name}, which is not in ${lib.name}.`);

// The list of headers, and toc.yaml for the site.
const listed = new Set(Object.values(lib.groups).flat()), groups = Object.entries(lib.groups).map(([name, files]) => [name, files.map(f => pages.find(p => p.file === f)).filter(Boolean)]).filter(([, p]) => p.length), rest = pages.filter(p => !listed.has(p.file)); if (rest.length) { console.log(`Not in a group in library.json: ${rest.map(p => p.file).join(', ')}`); groups.push(['Other headers', rest]); }
save('README', `${lib.name} API reference`, [`Every public header of ${lib.name} ${lib.version}, except lwIP's. It is made from the comments in the headers.`, other && `**New** and **Changed** compare it with ${lib.compare.name} ${lib.compare.version}. [All differences](differences.md) are also on one page.`, 'The last column shows how many functions have a description. The others are listed with their signature.', ...groups.map(([name, list]) => `## ${name}\n\n${table(['Header', 'What it is for', 'Described'], list.map(p => [`[\`${p.file}\`](${p.page}.md)`, p.about, p.functions ? `${p.documented} of ${p.functions}` : '']))}`)].filter(Boolean).join('\n\n'));
if (other) { const call = (t) => /function|macro/.test(t.kind), missing = [...other.files.keys()].filter(f => !mine.files.has(f) && [...other.things.values()].some(t => t.file === f)).sort();
  const lines = (list, to) => list.map(t => { const link = to && linkTo(t, 'differences'); return link ? `[${code(nameOf(t) + (call(t) ? '()' : ''))}](${link})` : code(nameOf(t) + (call(t) ? '()' : '')); }).join(', ');
  save('differences', `Differences from ${lib.compare.name}`, [`Made by comparing the headers of ${lib.name} ${lib.version} with ${lib.compare.name} ${lib.compare.version}. It shows what a compiler sees: names, types and values. It cannot show a function that kept its signature and now behaves differently.`, `## Headers only in ${lib.name}`, differences.filter(d => d.wholeFileNew).map(d => `- [\`${d.file}\`](${d.page}.md)`).join('\n'), `## Headers only in ${lib.compare.name}`, missing.map(f => `- \`${f}\``).join('\n'), ...differences.filter(d => !d.wholeFileNew && (d.fresh.length || d.changed.length || d.gone.length)).map(d => [`## ${d.file}`, d.fresh.filter(t => t.kind !== 'define').length && `**New:** ${lines(d.fresh.filter(t => t.kind !== 'define'), true)}`, d.fresh.some(t => t.kind === 'define') && `**New constants:** ${lines(d.fresh.filter(t => t.kind === 'define'))}`, d.changed.length && `**Changed:** ${lines(d.changed.map(([t]) => t), true)}`, d.gone.length && `**Not in ${lib.name}:** ${lines(d.gone)}`].filter(Boolean).join('\n\n'))].filter(Boolean).join('\n\n')); }
const pagesIn = (folder) => readdirSync(join(root, folder)).filter(f => f.endsWith('.md')).map(f => f.replace('.md', '')), titleOf = (p) => readFileSync(join(root, 'docs', `${p}.md`), 'utf8').match(/^# (.*)/m)[1], lost = pagesIn('docs').filter(p => !Object.values(lib.guides).flat().includes(p)); if (lost.length) throw new Error(`Not under "guides" in library.json: ${lost.join(', ')}`);
// The user docs link every name that the API pages describe: in the text, and in a line below each C example, from which the site makes links inside the example. A name that only the other library has leads to its docs on the site.
const isName = (n) => /[A-Z_]/.test(n) && n.length > 3, KINDS = ['function', 'macro', 'struct', 'union', 'typedef', 'enum', 'define'], basic = (t) => ['NULL', 'TRUE', 'FALSE'].includes(nameOf(t)) || [...lib.groups.Internals, 'gctypes.h', 'gcbool.h'].includes(t.file);
const members = new Map(kept.filter(t => t.kind === 'enum').flatMap(t => (t.values || []).map(v => [v.name, t])));
const apiLink = (n, isCall) => { if (mine.files.has(n) && byFile.has(n)) return `api/${pageOf(n)}.md`; if (!isName(n) && !isCall) return null;
  const found = (names.get(n) || []).filter(t => isName(n) || t.kind === 'function' || t.kind === 'macro'), t = KINDS.map(k => found.find(t => t.kind === k)).find(Boolean) || members.get(n); if (t) { const to = !basic(t) && linkTo(t, ''); return to ? `api/${to}` : null; }
  const o = other && isName(n) && [...other.things.values()].find(t => nameOf(t) === n && !basic(t)); return o ? `https://gamecube.guide/${lib.compare.name}/api/${pageOf(o.file)}/${/function|macro/.test(o.kind) ? '#' + slug(n) : ''}` : null; };
const linkText = (line) => /^#/.test(line) ? line : line.replace(/\[`([^`]+)`\]\((?:api\/|https:\/\/gamecube\.guide\/libogc2?\/api\/)[^)]*\)/g, (all, n) => apiLink(n.replace(/\(\)$|^#include <|>$/g, ''), true) ? `\`${n}\`` : all).split(/(\[[^\]]*\]\([^)]*\))/).map((part, i) => i % 2 ? part : part.replace(/`(?:#include <)?([\w/.-]+)(\(\)|>)?`/g, (all, n) => { const to = apiLink(n, true); return to ? `[${all}](${to})` : all; })).join('');
for (const p of pagesIn('docs')) { const f = join(root, 'docs', `${p}.md`), s = readFileSync(f, 'utf8').replace(/\nReference: .*\n/g, '');
  writeFileSync(f, s.split(/^(```[\s\S]*?^```\n)/m).map((part, i) => { if (!(i % 2)) return part.split('\n').map(linkText).join('\n'); if (!/^```c\b/.test(part)) return part;
    const code = part.replace(/^.*\n/, '').replace(/\/\/.*|"(?:\\.|[^"\\])*"/g, ''), links = [...new Set(code.match(/\b[A-Za-z_]\w*/g))].map(n => [n, apiLink(n, new RegExp(`\\b${n}\\s*\\(`).test(code))]).filter(([, to]) => to); return part + (links.length ? `\nReference: ${links.map(([n, to]) => `[\`${n}\`](${to})`).join(', ')}\n` : ''); }).join('')); }
const yaml = (list) => list.map(([p, t]) => `            ${p}: ${JSON.stringify(t)}`).join('\n');
writeFileSync(join(root, 'toc.yaml'), `# Made by tools/generate.mjs. The order of the pages on gamecube.guide.\nrootPage: index\nfiles:\n    index: README.md\n    api: docs/api/README.md\nheadings: { index: ${JSON.stringify(`${lib.name} docs`)} }\nsections:\n${Object.entries(lib.guides).map(([name, list]) => `    ${JSON.stringify(name)}:\n        pages:\n${yaml(list.map(p => [p, titleOf(p)]))}\n`).join('')}    "API reference":\n        side: API\n        pages:\n${yaml([['api', 'All headers'], ...(other ? [['api/differences', `Differences from ${lib.compare.name}`]] : [])])}\n${groups.map(([name, list]) => `    ${JSON.stringify(name)}:\n        side: API\n        folded: true\n        pages:\n${yaml(list.flatMap(p => [[`api/${p.page}`, p.file], ...(p.big ? [[`api/${p.page}-constants`, `${p.file}: constants`]] : [])]))}`).join('\n')}\n`);
if (existsSync(join(root, 'releases.json'))) writeReleases(root, lib); // its links lead to the pages above
// The version, in README.md.
const readme = join(root, 'README.md'), says = `These docs describe **[${lib.name} ${lib.version}](${lib.repo}/tree/${lib.commit})**, of ${lib.date}${lib.compare ? `, compared with [${lib.compare.name} ${lib.compare.version}](${lib.compare.repo}/tree/${lib.compare.commit}), of ${lib.compare.date}` : ''}.`; if (existsSync(readme)) writeFileSync(readme, readFileSync(readme, 'utf8').replace(/^These docs describe .*/m, () => says));
console.log(`${lib.name} ${lib.version}: ${pages.length} headers, ${count.functions} functions and macros, ${count.documented} described in the headers, ${count.written} in written/${other ? `, ${count.new} new, ${count.changed} changed` : ''}`);
