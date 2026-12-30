#!/usr/bin/env python3
"""Builds every program in docs/ and tests/ as the pages say, runs it in Dolphin and plays the test of the same name in tests/samples.py.
Every other C example in docs/ must be a part of one of these programs.

    python3 tools/test_samples.py [--image IMAGE] [NAME ...]

Needs Docker and gcdev (https://github.com/PorpoiseGC/gcdev), next to this folder or at $GCDEV. The evidence is in .cache/samples/runs.
"""
import argparse, importlib.util, json, os, re, shutil, subprocess, sys, textwrap, time, types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent; WORK = ROOT / '.cache/samples'
sys.path.insert(0, os.environ.get('GCDEV', str(ROOT.parent / 'gcdev')))
from gcdev.session import Dolphin, FlowError


def programs(root=ROOT):
    """The Makefile, screen.h and the programs, from the code blocks: ```make, ```c screen.h and ```c NAME.c."""
    makefile, headers, found, examples, changes = None, {}, {}, [], []
    for page in sorted((root / 'docs').glob('*.md')):
        for info, code in re.findall(r'^```(\S+[^\n]*)\n(.*?)^```$', page.read_text(), re.M | re.S):
            language, _, name = info.partition(' ')
            if language == 'make' and '.DEFAULT_GOAL' in code: makefile = code
            elif name.endswith('.h'): headers[name] = code
            elif name.endswith('.c'):
                if name[:-2] in found: sys.exit(f'Two programs have the name {name}')
                found[name[:-2]] = code
            elif language == 'c': examples.append((page.name, code))
            elif language == 'diff': changes.append((page.name, code))
    for extra in (root / 'tests').glob('*.c'): found[extra.stem] = extra.read_text()
    for extra in (root / 'tests').glob('*.h'): headers[extra.name] = extra.read_text()
    if (root / 'tests/Makefile').exists(): makefile = (root / 'tests/Makefile').read_text()
    whole = [c.splitlines() for c in [makefile, *found.values(), *headers.values()]]
    if root != ROOT: return whole
    def is_part(code, whole=whole): code = textwrap.dedent(code); n = len(code.splitlines()); return any(textwrap.dedent('\n'.join(p[i:i + n])).rstrip() == code.rstrip() for p in whole for i in range(len(p) - n + 1))
    loose = [f'{page}:\n{code}' for page, code in examples if not is_part(code)]
    other = json.loads((ROOT / 'library.json').read_text()).get('compare'); other = other and ROOT.parent / f"docs-{other['name']}"
    for page, code in changes:
        for sign, programs_there in (('+', whole), ('-', other and other.exists() and programs(other))):
            part = ''.join(l[1:] + '\n' for l in code.splitlines() if l[0] == sign)
            if programs_there and not is_part(part, programs_there): loose.append(f'{page}, the lines with {sign}:\n{part}')
    if loose: sys.exit('These examples are not in a tested program. Put the same lines in one in tests/:\n\n' + '\n'.join(loose))
    return makefile, headers, found


def read_text(picture, font):
    """The text in a picture, found by comparing it with the font inside the program."""
    w, h = map(int, subprocess.run(['magick', 'identify', '-format', '%w %h', picture], stdout=subprocess.PIPE, check=True).stdout.split())
    raw = subprocess.run(['magick', picture, '-grayscale', 'Rec601Luma', '-depth', '8', 'gray:-'], stdout=subprocess.PIPE, check=True).stdout
    rows = [int(''.join('1' if v > 64 else '0' for v in raw[y * w:(y + 1) * w]), 2) for y in range(h)]; letters = {font[c * 16:c * 16 + 16]: chr(c) for c in range(126, 32, -1)}
    cell = lambda x, y: letters.get(bytes(r >> w - 8 - x & 255 for r in rows[y:y + 16]), ' ')
    read = lambda ox, oy: [''.join(cell(x, y) for x in range(ox, w - 7, 8)).rstrip() for y in range(oy, h - 15, 16)]
    best = max((read(ox, oy) for ox in range(8) for oy in range(16)), key=lambda t: sum(len(l.replace(' ', '')) for l in t))
    return '\n'.join(best).rstrip()


# Dolphin only saves pictures while a program runs if it draws with the graphics chip, and these write text with the processor.
# So each program is built twice: once exactly as its page says, and once with this file beside it, which also sends the text to Dolphin's log.
LISTENER = r'''
#include <gccore.h>
#include <stdio.h>
#include <sys/iosupport.h>
static const devoptab_t *tv; static devoptab_t both;
static ssize_t copy(struct _reent *r, void *fd, const char *text, size_t length)
{
	static const char digits[] = "0123456789abcdef"; char line[129];
	for (size_t at = 0; at < length; at += 64) {
		size_t n = 0; for (; n < 64 && at + n < length; n++) { line[n * 2] = digits[text[at + n] >> 4 & 15]; line[n * 2 + 1] = digits[text[at + n] & 15]; }
		line[n * 2] = 0; SYS_Report("@tv %s\\n", line);
	}
	return tv->write_r(r, fd, text, length);
}
RESULT __real_CON_Init(void *, int, int, int, int, int);
RESULT __wrap_CON_Init(void *screen, int x, int y, int width, int height, int stride)
{
	__real_CON_Init(screen, x, y, width, height, stride);
	tv = devoptab_list[STD_OUT]; both = *tv; both.write_r = copy; devoptab_list[STD_OUT] = &both; SYS_Report("@tv\\n");
	RETURN
}
'''.replace('\\\\n', '\\n')


FIRST = 0 if json.loads((ROOT / 'library.json').read_text())['name'] == 'libogc2' else 1   # the number of the first row and column


def show(written):
    """The lines on the TV after this was written, with the escape codes that the pages use: move the cursor, clear the screen or the rest of a line, and colors."""
    rows, y, x = {}, 0, 0
    for m in re.finditer(r'\x1b\[(\d+);(\d+)H|\x1b\[2J|([^\x1b])|\x1b\[(K)|\x1b\[([\d;]+)m', written):
        if m[1]: y, x = max(int(m[1]) - FIRST, 0), max(int(m[2]) - FIRST, 0)
        elif m[4]: rows[y] = {c: v for c, v in rows.get(y, {}).items() if c < x}
        elif m[5]: pass
        elif not m[3]: rows, y, x = {}, 0, 0
        elif m[3] == '\n': y, x = y + 1, 0
        else: rows.setdefault(y, {})[x] = m[3]; x += 1
    return '\n'.join(''.join(rows.get(r, {}).get(c, ' ') for c in range(max(rows.get(r) or {0: 0}) + 1)).rstrip() for r in range(max(rows, default=0) + 1)).rstrip()


class Run(Dolphin):
    """What a test can use besides gcdev's own calls."""
    written = ''; colors = None
    def __init__(self, *a, **k):
        super().__init__(*a, **k); own = self.elf.with_args
        def last_step(args):                                          # gcdev asks for this after it wrote Dolphin's settings and before it starts Dolphin
            with open(self.tmp / 'Config/GFX.ini', 'a') as f: f.write('[Settings]\nFrameDumpsResolutionType = 2\nDumpFramesAsImages = True\n')   # the picture as the program drew it, not stretched
            pads = self.tmp / 'Config/GCPadNew.ini'; one = pads.read_text(); pads.write_text(one + ''.join(one.replace('[GCPad1]', f'[GCPad{n}]') for n in (2, 3, 4)))
            return own(args)
        self.elf.with_args = last_step
    def report(self, error, wall):
        """The last picture must show the text that the program wrote."""
        frames = self.frames()
        if not error and frames:
            said, drawn = self.on_tv(), read_text(frames[-1], self.elf.read(self.elf.data['console_font_8x16'][0], 4096)); words = lambda t: textwrap.dedent(t).strip('\n')   # the margin is not the same in both libraries
            if words(said) != words(drawn): error = f'the picture does not show what the program wrote.\n--- wrote\n{said}\n--- picture\n{drawn}'
            else: self.checks.append({'ok': True, 'message': 'the picture shows the text'})
            if not error and self.colors:
                raw = subprocess.run(['magick', frames[-1], '-depth', '8', 'rgb:-'], stdout=subprocess.PIPE, check=True).stdout; names = {(True, True, True): 'white', (True, False, False): 'red', (False, False, False): 'black'}
                seen = {names.get(c, str(c)) for c in {tuple(v > 200 for v in raw[i:i + 3]) for i in range(0, len(raw), 3)}} - {'black'}
                if seen != self.colors: error = f'the picture has the colors {seen}'
                else: self.checks.append({'ok': True, 'message': 'the colors are right'})
        elif not error: error = 'Dolphin made no picture'
        return super().report(error, wall)
    def line(self, l):
        if l.startswith('@tv'): self.written = self.written + bytes.fromhex(l[4:]).decode('latin1') if l[4:] else ''
        else: super().line(l)
    def on_tv(self): return show(self.written)
    def see(self, pattern, timeout=40):
        """Wait until the TV shows this."""
        last = ['']
        def look(): last[0] = self.on_tv(); return re.search(pattern, last[0])
        try: m = self.until(f'the text /{pattern}/', look, timeout)
        except FlowError as e: raise FlowError(f'{e}. The TV shows:\n{last[0]}') from None
        self.checks.append({'ok': True, 'message': f'saw /{pattern}/'}); return m
    def ends(self, timeout=10):
        """The program must leave by itself, as after START."""
        end = time.time() + timeout
        while self.alive():
            if time.time() > end: raise FlowError('the program did not end')
            time.sleep(.05)
        self.checks.append({'ok': True, 'message': 'the program ended'})


def build(makefile, headers, wanted, image):
    returns = json.loads((ROOT / 'library.json').read_text())['name'] == 'libogc2'                     # what CON_Init returns
    for name, code in wanted.items():
        d = WORK / 'build' / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        for f, text in {'Makefile': makefile, 'main.c': code, **headers}.items(): (d / f).write_text(text)
        d = WORK / 'listening' / name; shutil.rmtree(d, ignore_errors=True); shutil.copytree(WORK / 'build' / name, d)
        (d / 'listener.c').write_text(LISTENER.replace('RESULT', 's32' if returns else 'void').replace('RETURN', 'return 0;' if returns else ''))
    each = lambda folder, more: f'for d in {" ".join(wanted)}; do (echo "== {folder}/$d"; make --no-print-directory -C {folder}/$d {more} && test -s {folder}/$d/program.dol) > {folder}/$d/log 2>&1 & done; wait; cat {folder}/*/log; for d in {" ".join(wanted)}; do test -s {folder}/$d/program.dol || exit 1; done'
    r = subprocess.run(['docker', 'run', '--rm', '-v', f'{WORK}:/work', '-w', '/work', image, 'sh', '-c', each('build', '') + '; ' + each('listening', "'LIBS=-Wl,--wrap=CON_Init -logc -lm'")], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode or 'warning:' in r.stdout: sys.exit(r.stdout + '\nA program does not build without errors and warnings.')


def play(name, test):
    # Tests that name the same card use it one after the other, as a player would.
    card = WORK / 'cards' / getattr(test, 'card', name.replace(':', '-')); card.mkdir(parents=True, exist_ok=True)
    project = types.SimpleNamespace(c={'region': getattr(test, 'region', 'NTSC-U')}, out=WORK, addresses=lambda elf, names: {}, addr2line=lambda elf, at: [hex(a) for a in at])
    run = Run(project, WORK / 'listening' / name.split(':')[0] / 'program.elf', label=name.replace(':', '-'), settings={'GCIFolderAPathOverride': card} | getattr(test, 'settings', {}), video=False, quiet=True); run.card = card; run.colors = getattr(test, 'colors', None)
    def careful(gc):                                                  # a mistake in a test is a failure of that test only
        try: test(gc)
        except FlowError: raise
        except Exception as e: raise FlowError(f'the test itself failed: {e!r}') from e
    return run.run(careful)


def main():
    a = argparse.ArgumentParser(); a.add_argument('names', nargs='*'); a.add_argument('--image', default=json.loads((ROOT / 'library.json').read_text())['image']); a = a.parse_args()
    makefile, headers, found = programs()
    spec = importlib.util.spec_from_file_location('samples', ROOT / 'tests/samples.py'); tests = importlib.util.module_from_spec(spec); spec.loader.exec_module(tests)
    untested = set(found) - {t.split(':')[0] for t in tests.TESTS}
    if untested and not a.names: sys.exit('No test in tests/samples.py for: ' + ', '.join(sorted(untested)))
    todo = {t: f for t, f in tests.TESTS.items() if not a.names or t.split(':')[0] in a.names}
    build(makefile, headers, {n: found[n] for n in dict.fromkeys(t.split(':')[0] for t in todo)}, a.image)
    shutil.rmtree(WORK / 'cards', ignore_errors=True); queues = {}
    for t, f in todo.items(): queues.setdefault(getattr(f, 'card', t), []).append(t)
    with ThreadPoolExecutor(4) as pool: results = [r for q in pool.map(lambda q: [(t, play(t, todo[t])) for t in q], queues.values()) for r in q]
    for t, r in results: print(f"{'ok  ' if r['pass'] else 'FAIL'} {t}: {r['checks']['passed']} checks, {r['seconds']} s" + ('' if r['pass'] else f"\n     {r['error']}\n     {r['folder']}"))
    sys.exit(not all(r['pass'] for _, r in results))


if __name__ == '__main__': main()
