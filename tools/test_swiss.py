#!/usr/bin/env python3
"""Starts tests/swiss.c from an SD card with the real Swiss in Dolphin, and checks what the program gets.

    python3 tools/test_samples.py --build swiss
    python3 tools/test_swiss.py swiss_rNNNN.dol

Get Swiss from https://github.com/emukidid/swiss-gc/releases. Needs gcdev (https://github.com/PorpoiseGC/gcdev), next to this folder or at $GCDEV, and macOS, which puts the files on the card. The evidence is in .cache/samples/swiss.
"""
import json, os, re, shutil, subprocess, sys, types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent; WORK = ROOT / '.cache/samples'
sys.path.insert(0, os.environ.get('GCDEV', str(ROOT.parent / 'gcdev')))
from gcdev import card, session
from test_samples import show
LIBOGC2 = json.loads((ROOT / 'library.json').read_text())['name'] == 'libogc2'

# Each case: the program on the card, more files, more lines in Swiss's settings, a component cable or not, and what the TV must show.
there = ['Level: found']
CASES = {
    'arguments': ('homebrew/show.dol', {'homebrew/show.cli': 'level=3\r\nmusic off\r\n'}, [], False, ['Arguments: 3', 'sd:/homebrew/show.dol', 'level=3', 'music off', 'Folder: sd:/homebrew', *there]),
    'image': ('apps/show/boot.dol', {'apps/show/data.iso': '\0' * 32768}, [], False, ['Arguments: 1', 'sd:/apps/show/data.iso', 'Folder: sd:/apps/show', *there]),
    'settings': ('homebrew/show.dol', {}, ['System Language=French'], False, ['Language: fr_FR.UTF-8', 'Sound: STEREO'] if LIBOGC2 else ['Language: not set', 'Sound: not set']),
    '480p': ('homebrew/show.dol', {}, ['Apps Video Mode=480p'], True, ['Mode: 480p, component cable: yes']),
    '480i': ('homebrew/show.dol', {}, ['Apps Video Mode=480i'], True, ['Mode: 480i, component cable: yes'] if LIBOGC2 else ['Mode: 480p, component cable: yes']),
}

cables = set(); start = subprocess.Popen
def with_cable(command, **more): return start([command[0], '-C', 'SYSCONF.IPL.PGS=True', *command[1:]] if cables & set(command) else command, **more)
session.subprocess = types.SimpleNamespace(**{**vars(subprocess), 'Popen': with_cable})


def on_tv(d):
    """The text on the TV, from the lines that the listener of test_samples.py writes."""
    written = ''
    for l in re.findall(r'^@tv ?(.*)$', d.text, re.M): written = written + bytes.fromhex(l).decode('latin1') if l else ''
    return show(written)


def play(name, swiss):
    program, files, settings, cable, wanted = CASES[name]; out = WORK / 'swiss' / name; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    image, mount, built = out / 'card.img', out / 'card', WORK / 'listening/swiss'; card.make(image, 256, {}); mount.mkdir()
    subprocess.run(['hdiutil', 'attach', '-quiet', '-nobrowse', '-imagekey', 'diskimage-class=CRawDiskImage', '-mountpoint', mount, image], check=True)
    try:
        ini = '\r\n'.join(['#!!Swiss Settings Start!!', 'InitNetwork=No', f'Autoload=sdc:/{program}', *settings, '#!!Swiss Settings End!!', ''])
        for f, text in {**files, 'swiss/settings/global.ini': ini, str(Path(program).parent / 'data/level1.txt'): 'one'}.items(): (mount / f).parent.mkdir(parents=True, exist_ok=True); (mount / f).write_bytes(text.encode())
        shutil.copyfile(built / 'program.dol', mount / program)
    finally: subprocess.run(['hdiutil', 'detach', '-quiet', mount], check=True)
    project = types.SimpleNamespace(c={'region': 'NTSC-U'}, addresses=lambda *a: {}, out=out)
    d = session.Dolphin(project, built / 'program.elf', label='run', out=out, video=False, quiet=True, sd=image, program=swiss, settings={'EnableCheats': 'True'}); d.elf.data = {}   # EnableCheats: see gcdev/boot.py
    if cable: cables.add(str(d.tmp))
    try: d.start(); d.until('the program to show its mode', lambda: 'cable: ' in on_tv(d), 30); d.wait(.5); d.shot('tv', force=True); error = None
    except session.FlowError as e: error = str(e)
    finally: d.stop(); d.pump(); image.unlink(); shown = [l.strip() for l in on_tv(d).splitlines() if l.strip()]; (out / 'log').write_text(d.text); shutil.rmtree(d.tmp, ignore_errors=True)
    missing = [w for w in wanted if w not in shown]
    if error or missing: print(f'FAIL  {name}: ' + (error or f"no line {', '.join(missing)} in:\n" + '\n'.join(shown[-14:])), flush=True); return False
    print(f'ok    {name}', flush=True); return True


if __name__ == '__main__':
    if len(sys.argv) < 2 or not Path(sys.argv[1]).is_file(): sys.exit(__doc__)
    if not (WORK / 'listening/swiss/program.dol').exists(): sys.exit('First run: python3 tools/test_samples.py --build swiss')
    with ThreadPoolExecutor(3) as pool: results = list(pool.map(lambda n: play(n, Path(sys.argv[1]).resolve()), CASES))
    print(f'{sum(results)} of {len(results)} are right'); sys.exit(not all(results))
