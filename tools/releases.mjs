// Makes docs/releases from the library's releases on GitHub, or from its commits. Needs Node 22 and git. See "Add a new release" in README.md.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const KINDS = ['Additions', 'Changes', 'Fixes', 'Removals'], BORING = /^(merge |bump |ditto\b|v?\d+\.\d+|(update|tweak) (readme|pkgbuild|changelog|\.?gitignore|version)\b|(increase|update) version)/i;
const kindOf = (text) => { const s = text.replace(/^[\w./ +-]{1,24}: */, '').replace(/^\W+/, ''); return /^(re-?)?(add|implement|support|introduce|expose|export|allow|enable|define|new\b|initial)/i.test(s) ? 'Additions' : /^(\w+ )?(fix|correct|prevent|avoid|resolve|work ?around|restore|don't|handle)|\bfix(es|ed)?\b/i.test(s) ? 'Fixes' : /^(remove|drop|delete|revert|disable|get rid)/i.test(s) ? 'Removals' : 'Changes'; };
const longDate = (d) => new Date(d).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }), monthName = (m) => new Date(m + '-01').toLocaleDateString('en-GB', { month: 'long', year: 'numeric', timeZone: 'UTC' });

/** Asks GitHub and git what there is, and saves it in releases.json. */
async function collect(root, lib) {
  const dir = join(root, '.cache', lib.name), git = (...args) => execFileSync('git', ['-C', dir, ...args], { maxBuffer: 1 << 28, stdio: ['pipe', 'pipe', 'inherit'] }).toString().trim();
  if (!existsSync(join(dir, '.git'))) { mkdirSync(join(root, '.cache'), { recursive: true }); execFileSync('git', ['clone', '--quiet', '--filter=blob:none', '--no-checkout', lib.repo, dir]); }
  git('fetch', '--quiet', '--tags', 'origin'); git('remote', 'set-head', 'origin', '--auto');
  // Each line of the first part of a message is a change of its own. A line that starts with a small letter goes on from the one before.
  const commits = (range) => git('log', '--no-merges', '--format=%x01%h %cs%n%B', ...range).split('\x01').filter(Boolean).map(c => { const [top, ...lines] = c.trim().split('\n'), [hash, date] = top.split(' '), changes = [];
    for (const line of lines.join('\n').trim().split(/\n\s*\n/)[0].split('\n')) { const s = line.trim(); if (!s || /^(co-authored|signed-off)-by:/i.test(s)) continue; if (/^[a-z]/.test(s) && changes.length) changes[changes.length - 1] += ' ' + s; else changes.push(s.replace(/^[*-] /, '')); } return { hash, date, changes: changes.filter(s => !BORING.test(s)) }; });
  if (lib.releases.by === 'month') { // every commit is a version, with the number of commits as its name
    const all = commits([`${lib.releases.after}..origin/HEAD`]), months = [...Map.groupBy(all, c => c.date.slice(0, 7))], last = new Map(months.map(([m, list]) => [m, +git('rev-list', '--count', list[0].hash)])); // the newest is first
    return months.sort(([a], [b]) => b.localeCompare(a)).map(([month, list], i, all) => { const before = all[i + 1]; return { name: month, date: list[0].date, from: before ? last.get(before[0]) + 1 : +git('rev-list', '--count', list.at(-1).hash), to: last.get(month), after: before ? before[1][0].hash : lib.releases.after, at: list[0].hash, commits: list.filter(c => c.changes.length).map(({ hash, changes }) => ({ hash, changes })) }; }).filter(r => r.commits.length);
  }
  const notes = new Map(); for (let page = 1; ; page++) { const answer = await fetch(`https://api.github.com/repos/${new URL(lib.repo).pathname.slice(1)}/releases?per_page=100&page=${page}`, { headers: process.env.GITHUB_TOKEN ? { authorization: `Bearer ${process.env.GITHUB_TOKEN}` } : {} }); if (!answer.ok) throw new Error(`GitHub says ${answer.status}`); const list = await answer.json(); for (const r of list) if (!r.draft) notes.set(r.tag_name, r); if (list.length < 100) break; }
  const tags = git('for-each-ref', 'refs/tags', '--sort=creatordate', '--format=%(refname:short) %(creatordate:short)').split('\n').map(l => l.split(' ')).filter(([t]) => /^v\d/.test(t)).sort(([a], [b]) => a.localeCompare(b, 'en', { numeric: true }));
  return tags.map(([tag, date], i) => { const r = notes.get(tag), before = tags[i - 1]?.[0], text = r?.body?.replace(/\r/g, '').trim(); return { name: tag, date, before, onGitHub: !!r, ...(text ? { notes: text } : { commits: before ? commits([`${before}..${tag}`]).filter(c => c.changes.length).map(({ hash, changes }) => ({ hash, changes })) : [] }) }; }).reverse();
}

/** Writes docs/releases and its part of toc.yaml, from releases.json. */
export function writeReleases(root, lib) {
  const list = JSON.parse(readFileSync(join(root, 'releases.json'))), byMonth = lib.releases.by === 'month', out = join(root, 'docs/releases'); rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
  const api = new Map(readdirSync(join(root, 'docs/api')).filter(f => !/^(README|differences)/.test(f)).flatMap(f => [...readFileSync(join(root, 'docs/api', f), 'utf8').matchAll(/^### (\w{4,})$/gm)].filter(([, n]) => /[A-Z_]/.test(n)).map(([, n]) => [n, `../api/${f}#${n.toLowerCase()}`])));
  const word = (w) => { const to = api.get(w.replace(/\(\)$/, '')); return to ? `[\`${w}\`](${to})` : /_/.test(w) ? `\`${w}\`` : w; };
  /** One change as Markdown: names lead to the API, and people, pull requests and commits to GitHub. */
  const say = (s) => { const links = [], keep = (md) => `\x02${links.push(md) - 1}\x03`; s = s.replace(/,?\s+(?:(?:by|from)\s+)?@([\w-]+)\s+(?:in )?(?=https?:)/g, ', by @$1 in ').replace(/(https?:\S+) and (?=https?:)/g, '$1 ');
    s = s.replace(/`[^`]+`/g, c => keep(word(c.slice(1, -1)).replace(/^[^[`]+$/, '`$&`'))).replace(/\[([^\]]+)\]\((https?:[^)]+)\)/g, m => keep(m)).replace(/https?:\S+\/(?:pull|issues)\/(\d+)/g, (u, n) => keep(`[#${n}](${u})`)).replace(/https?:\S+\/commit\/(\w+)/g, (u, h) => keep(`[\`${h.slice(0, 7)}\`](${u})`)).replace(/(^|\s)@([\w-]+)/g, (_, a, who) => a + keep(`[${who}](https://github.com/${who})`));
    s = s.replace(/\b[0-9a-f]{40}\b/g, h => keep(`[\`${h.slice(0, 7)}\`](${lib.repo}/commit/${h})`)); s = byMonth ? s.replace(/ \(#\d+\)$/, '') : s.replace(/(^|[\s(])#(\d+)\b/g, (_, a, n) => a + keep(`[#${n}](${lib.repo}/issues/${n})`)); s = s.replace(/[\w]+(?:\(\))?/g, (w, at) => /[\x02]\d*$/.test(s.slice(0, at)) ? w : /_/.test(w) || api.has(w.replace(/\(\)$/, '')) ? keep(word(w)) : w).replace(/[\\*<>[\]_]/g, '\\$&').replace(/\x02(\d+)\x03/g, (_, i) => links[i]); return /^[\w./-]+ ?:/.test(s) ? s : s[0].toUpperCase() + s.slice(1); };
  const pages = list.map(r => {
    const groups = new Map(), add = (kind, text) => groups.set(kind, [...(groups.get(kind) || []), text]), intro = []; let head = null, last = null;
    if (r.notes) for (const line of r.notes.split('\n')) { const h = line.match(/^#+ *(.*?):?\s*$/), item = line.match(/^(\s*)[*-] +(.*?)\s*$/);
      if (h) head = /^(what's changed|(other )?changes)$/i.test(h[1]) ? null : /^fixes$/i.test(h[1]) ? 'Fixes' : /^features$/i.test(h[1]) ? 'Additions' : h[1][0].toUpperCase() + h[1].slice(1).toLowerCase();
      else if (item && item[1].length > 1 && last) groups.get(last)[groups.get(last).length - 1] += `\n  - ${say(item[2])}`;
      else if (item) { last = head || kindOf(item[2]); add(last, head === 'New contributors' ? say(item[2].replace(/ made their first contribution in /, ' in ')) : say(item[2])); }
      else if (line.trim() && !/full changelog|devkitPro.pacman/i.test(line)) intro.push(say(line.trim())); }
    else for (const { hash, changes } of r.commits) for (const s of changes) add(kindOf(s), `${say(s)} ([\`${hash}\`](${lib.repo}/commit/${hash}))`);
    const order = (k) => k === 'New contributors' ? 9 : KINDS.indexOf(k) < 0 ? 8 : KINDS.indexOf(k), sorted = [...groups].sort(([a], [b]) => order(a) - order(b)), title = byMonth ? monthName(r.name) : r.name, docs = byMonth ? (+lib.version.match(/^r(\d+)/)[1] >= r.from && +lib.version.match(/^r(\d+)/)[1] <= r.to) : r.name === lib.version;
    const counts = sorted.filter(([k]) => k !== 'New contributors').map(([k, items]) => `${items.length} ${items.length === 1 ? k.replace(/xes$/, 'x').replace(/s$/, '').toLowerCase() : k.toLowerCase()}`), when = byMonth ? r.from === r.to ? `r${r.to}` : `r${r.from} to r${r.to}` : longDate(r.date);
    const compare = byMonth ? `${lib.repo}/compare/${r.after}...${r.at}` : r.before && `${lib.repo}/compare/${r.before}...${r.name}`, source = r.onGitHub ? `${lib.repo}/releases/tag/${r.name}` : byMonth ? compare : `${lib.repo}/tree/${r.name}`;
    const about = [byMonth ? `Versions ${when} of ${lib.name}.` : `Released on ${when}.`, docs && (byMonth ? `These docs describe one of them, ${lib.version}.` : 'These docs describe this version.'), compare && `[All the code that changed](${compare})`].filter(Boolean).join(' '), why = !r.notes && !byMonth ? r.before ? 'This version has no release notes. These are its commits.' : 'This is the first version with a tag in git, so there is no list of changes.' : '';
    writeFileSync(join(out, `${r.name}.md`), `<!-- Made by tools/releases.mjs from ${source} . Do not edit. -->\n\n# ${lib.name} ${title}\n\n${[about, why, ...intro, ...sorted.map(([k, items]) => `## ${k}\n\n${items.map(i => `- ${i}`).join('\n')}`)].filter(Boolean).join('\n\n')}\n`);
    return { name: r.name, title, when, counts, docs, group: byMonth ? r.name.slice(0, 4) : `Version ${r.name.match(/\d+/)[0]}` };
  });
  const groups = [...Map.groupBy(pages, p => p.group)], intro = byMonth ? `${lib.name} has no numbered releases. Every commit is a new version, and its name is the number of commits so far, such as ${lib.version.split('.')[0]}. This page shows them by month. The words come from the [commits](${lib.repo}/commits), without changes to the README and the package.` : `The words come from [the releases on GitHub](${lib.repo}/releases). A version without notes shows its commits.`;
  writeFileSync(join(out, 'README.md'), `<!-- Made by tools/releases.mjs from ${lib.repo}/${byMonth ? 'commits' : 'releases'} . Do not edit. -->\n\n# ${lib.name} releases\n\nEvery version of ${lib.name}${byMonth ? ' since it left libogc' : ''}, the newest first. These docs describe ${lib.version}.\n\n${intro}\n\n${groups.map(([g, list]) => `## ${g}\n\n${list.map(p => `- [${p.title}](${p.name}.md)${p.docs ? ' **These docs**' : ''}<br>${p.when}${p.counts.map(c => `\n  - ${c}`).join('')}`).join('\n')}`).join('\n\n')}\n`);
  const toc = join(root, 'toc.yaml'), mark = '    # The releases, made by tools/releases.mjs.\n'; writeFileSync(toc, readFileSync(toc, 'utf8').split(mark)[0].replace(/^    releases: .*\n/m, '').replace(/^    api: .*\n/m, '$&    releases: docs/releases/README.md\n') + `${mark}    "Releases":\n        side: Releases\n        pages:\n            releases: "All releases"\n${groups.map(([g, list], i) => `    "${byMonth ? `Versions of ${g}` : g}":\n        side: Releases\n${i ? '        folded: true\n' : ''}        pages:\n${list.map(p => `            "releases/${p.name}": "${p.title}"\n`).join('')}`).join('')}`);
  return pages;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const root = fileURLToPath(new URL('..', import.meta.url)), lib = JSON.parse(readFileSync(join(root, 'library.json')));
  if (!process.argv.includes('--again')) writeFileSync(join(root, 'releases.json'), JSON.stringify(await collect(root, lib), null, 1) + '\n'); // --again: the same list, new pages
  const pages = writeReleases(root, lib); console.log(`${lib.name}: ${pages.length} releases, the newest is ${pages[0].title} (${pages[0].when})${pages[0].docs ? '' : `. The API reference still describes ${lib.version}: see "Regenerate" in README.md`}`);
}
