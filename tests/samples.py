import re
"""One test for each program in docs/ and tests/, by name. `save:again` is a second test of the program `save`. See tools/test_samples.py."""
import struct


def leave(gc): gc.wait(.2); gc.hold('START'); gc.ends()
def tap(gc, button, text): gc.hold(button); gc.see(text); gc.release(button); gc.wait(.3)   # hold it until the TV shows the effect, so that a slow computer loses no press
def ready(gc, text): gc.see(text); gc.wait(1)                     # the controller takes a moment to be found


def hello(gc): ready(gc, 'Hello, GameCube! Press START to leave'); leave(gc)


# The basics
def loop(gc): ready(gc, '60 frames in a second'); gc.see(r'Updates: \d{2,}'); leave(gc)
def loop_pal(gc): ready(gc, '50 frames in a second'); gc.see(r'Updates: \d{2,}'); leave(gc)
loop_pal.region = 'PAL'

def text(gc):
    ready(gc, r'^  Lives: 3\n  Game over\n(.*\n)*.*\d\d columns, \d\d rows'); gc.see(r'\n {9,10}Score: 0'); tap(gc, 'A', r'Score: 5$|Score: 5\n')
    tap(gc, 'B', r'^\s*Score: 5\s*$'); leave(gc)

def text_color(gc): ready(gc, 'Game over'); leave(gc)
text_color.colors = {'red', 'white'}   # in the last picture


# Controllers
def buttons(gc):
    ready(gc, r'Coins: 0\n\s*Shield: off\n\s*Position: 0, 0\n\s*Speed: 0')
    for n in range(1, 4): tap(gc, 'A', f'Coins: {n}\\b')
    gc.hold('B'); gc.see('Shield: on'); gc.release('B'); gc.see('Shield: off')
    gc.stick(.05, 0); gc.wait(.3); gc.see(r'Position: 0, 0\b')    # drift
    gc.stick(1, 0); gc.see(r'Position: \d{2,}, 0\b'); gc.stick(0, 1); gc.see(r'Position: \d+, -\d{2,}'); gc.stick(0, 0)   # up is smaller
    gc.trigger('R', .5); gc.see(r'Speed: [34]\b'); gc.trigger('R', 0); gc.see('Speed: 0'); gc.expect('all the way' not in gc.on_tv(), 'half a pull is no click')
    tap(gc, 'R', 'The right trigger is all the way in'); leave(gc)

def menu(gc):
    ready(gc, r'> New game'); tap(gc, 'D_DOWN', '> Continue'); gc.stick(0, -1); gc.see('> Options')
    gc.wait(.5); gc.see('> Options'); gc.stick(0, 0); gc.wait(.2)
    tap(gc, 'D_DOWN', '> Options')                       # the end of the list
    gc.stick(0, 1); gc.see('> Continue'); gc.wait(.5); gc.see('> Continue')   # one push, one row
    gc.stick(0, 0); tap(gc, 'D_UP', '> New game'); leave(gc)

def rumble(gc): ready(gc, 'Rumble: off'); tap(gc, 'A', 'Rumble: on'); gc.see('Rumble: off'); leave(gc)

def players(gc): ready(gc, 'Scores: 0 0 0 0'); tap(gc, 'A', 'Scores: 1 1 0 0'); leave(gc)   # both controllers get the same buttons here
players.settings = {'SIDevice0': 6, 'SIDevice1': 6, 'SIDevice2': 0, 'SIDevice3': 0}

def ports(gc): ready(gc, 'Connected: 1 0 1 0'); gc.wait(1); gc.expect('Plug' not in gc.on_tv(), 'the message shows although a controller is there'); leave(gc)
ports.settings = {'SIDevice0': 6, 'SIDevice1': 0, 'SIDevice2': 6, 'SIDevice3': 0}
def ports_empty(gc): gc.see('Plug a controller into port 1'); gc.see('Connected: 0 0 1 0')
ports_empty.settings = {'SIDevice0': 0, 'SIDevice1': 0, 'SIDevice2': 6, 'SIDevice3': 0}


# Memory cards
def save(gc):
    ready(gc, r'Count: 0\s*\n\s*There is no save yet')
    tap(gc, 'A', r'Count: 1\s*\n\s*Done\.'); gc.wait(.2); tap(gc, 'A', r'Count: 2\s*\n\s*Done\.'); gc.wait(2); leave(gc)   # Dolphin writes the card to a file a little later
def save_again(gc):
    f = next(gc.card.rglob('*.gci')).read_bytes(); entry, data = f[:64], f[64:]   # the file as a card manager sees it
    gc.expect(entry[:6] == b'DEMO00' and entry[8:15] == b'counter', f'wrong name or codes: {entry[:40]}')
    icon, icon_format, icon_speed = struct.unpack('>IHH', entry[0x2c:0x34]); blocks, _, comment = struct.unpack('>HHI', entry[0x38:0x40])
    gc.expect((icon, icon_format, icon_speed, blocks, comment) == (64, 2, 3, 1, 0), f'wrong status: {(icon, icon_format, icon_speed, blocks, comment)}')
    gc.expect(data[:8] == b'Counter\0' and data[32:55] == b'How often A was pressed' and len(data) == 8192, 'wrong contents')
    ready(gc, r'Count: 2\s*\n\s*Done\.')
def save_list(gc): ready(gc, r'DEMO\s+counter\s+1 blocks\n\s*\n\s*(\d+) blocks are free'); leave(gc)
def save_delete(gc): ready(gc, 'Count: 2'); tap(gc, 'Y', r'Count: 0\s*\n\s*Done\.'); gc.wait(.2); tap(gc, 'Y', 'There is no save yet'); leave(gc)
def list_empty(gc): ready(gc, r'^\s*(\d+) blocks are free'); leave(gc)
def save_no_card(gc): ready(gc, 'There is no memory card in Slot A'); tap(gc, 'A', r'Count: 1\s*\n\s*There is no memory card'); leave(gc)
def list_no_card(gc): ready(gc, 'The card in Slot A gives error -3'); leave(gc)
for test in (save, save_again, save_list, save_delete, list_empty): test.card = 'one card'
save_no_card.settings = list_no_card.settings = {'SlotA': 255}


# Time and threads
def clock(gc):
    ms = int(gc.see(r'Loading took (\d+) ms')[1]); gc.expect(250 <= ms < 275, f'250 ms took {ms} ms')
    gc.see(r'20\d\d-[01]\d-[0-3]\d [0-2]\d:[0-5]\d'); gc.see(r'\n\s*0 seconds'); gc.see('3 seconds'); leave(gc)

def worker(gc):
    gc.see(r'Working\. \d+ frames so far'); gc.see('There are 41538 primes below 500000', 40)
    gc.expect(int(gc.see(r'Working\. (\d+) frames')[1]) > 20, 'the main thread did not go on drawing'); gc.wait(.5); leave(gc)
def worker_stop(gc): ready(gc, 'Working'); leave(gc)              # leaves while the thread still works
def lock(gc): ready(gc, '2 threads counted to 200000'); leave(gc)
def jobs(gc):
    ready(gc, r'asked for: 0\n\s*Jobs done: 0')
    for n in range(1, 4): tap(gc, 'A', f'asked for: {n}')
    gc.see('Jobs done: 3'); leave(gc)
def jobs_stop(gc): ready(gc, 'asked for: 0'); tap(gc, 'A', 'asked for: 1'); tap(gc, 'A', 'asked for: 2'); leave(gc)

# What the pages say, without a program of its own on a page: tests/claims.c
def claims(gc):
    gc.see('end of claims', 30); text = gc.on_tv()
    for line in ('main priority 64', 'threads 15', 'semaphore over its limit: error', 'timed wait: ETIMEDOUT after 200 ms', 'full queue: sent 1, then 2', 'timed send: gave up', 'second mount call works', 'write of 100 bytes: -128', 'read of 100 bytes: -128', 'name of 33: -12'): gc.expect(line in text, f'not true: {line}. The TV shows:\n{text}')

def timed(gc): gc.see('Waiting'); gc.see('No job came in a second')

def both(gc): gc.see('work area 40960, result of the network call 4 bytes')

# Drawing and 3D
def near(a, b, by=28): return all(abs(x - y) <= by for x, y in zip(a, b))
def is_color(gc, x, y, color, what): got = gc.picture()(x, y); gc.expect(near(got, color), f'{what} has the color {got}, not {color}')
def ball(gc):
    gc.wait(2); yellow, blue, green = (255, 214, 49), (20, 24, 60), (46, 139, 87)
    is_color(gc, .5, .5, yellow, 'the ball'); is_color(gc, .1, .1, blue, 'the sky'); is_color(gc, .1, .95, green, 'the ground'); is_color(gc, .477, .468, blue, 'the corner of the ball')
    gc.stick(1, 0); gc.wait(.5); gc.stick(0, 0); gc.wait(.5); p = gc.picture(); gc.expect(near(p(.5, .5), blue), 'the ball did not leave'); gc.expect(any(near(p(x / 100, .5), yellow) for x in range(55, 100)), 'the ball is not on the right')
    gc.stick(0, 1); gc.wait(.3); gc.stick(0, 0); gc.wait(.5); p = gc.picture(); gc.expect(any(near(p(x / 100, y / 100), yellow) for x in range(55, 100) for y in range(1, 45)), 'the ball did not go up'); leave(gc)
def cube(gc):
    colors = [(0xE4, 0x57, 0x2E), (0x17, 0xBE, 0xBB), (0xFF, 0xC9, 0x14), (0x2E, 0x8B, 0x57), (0x7D, 0x5B, 0xA6), (0xF2, 0xF2, 0xF2)]; seen = set(); gc.wait(1.5)
    for _ in range(14):
        p = gc.picture(); here = {i for i, c in enumerate(colors) for x in range(25, 76, 2) for y in range(20, 81, 3) if near(p(x / 100, y / 100), c, 20)}; gc.expect(1 <= len(here) <= 3, f'{len(here)} sides show at once'); seen |= here; gc.wait(.45)
    is_color(gc, .02, .02, (20, 24, 60), 'the background'); gc.expect(len(seen) == 5 and 4 in seen, f'these sides were seen: {sorted(seen)}'); leave(gc)   # from above, never the bottom


# Sound, files, discs, the network, memory and debugging
def loud(s): return max(map(abs, s), default=0)
def sound(gc):
    ready(gc, 'A: beep'); gc.expect(loud(gc.sound(.5)[0]) < 50, 'there is sound before a press')
    gc.hold('A'); s, rate = gc.sound(2); gc.release('A'); on = [i for i, v in enumerate(s) if abs(v) > 500]; gc.expect(on, 'the beep makes no sound')
    part = s[on[0]:on[-1]]; long = len(part) / rate; pitch = sum(a < 0 <= b for a, b in zip(part, part[1:])) / long; gc.expect(.45 < long < .55 and 430 < pitch < 450, f'the beep takes {long:.2f} s at {pitch:.0f} Hz')
    gc.hold('B'); gc.sound(.5); gc.release('B'); s, rate = gc.sound(2); step = rate // 20; gc.expect(len(s) > rate and all(loud(s[i:i + step]) > 1000 for i in range(0, len(s) - step, step)), 'the hum has gaps')
    gc.hold('X'); gc.sound(.7); gc.release('X'); gc.expect(loud(gc.sound(.7)[0]) < 50, 'the hum goes on after X'); leave(gc)
def files(gc): gc.see(r'(?i)Hello\n(.*\n)*\s*data\.d/'); gc.see('(?i)hello.txt')
files.sd = {'one.txt': b'1', 'data/': b''}
def files_no_card(gc): gc.see('There is no SD card')
DISC = {'hello.txt': b'Hello from the disc\n'}
def discs(gc): gc.see(r'The disc is called ?\n\s*Hello from the disc')      # this disc has Joliet names, so no label
def disc_data(gc): gc.see('The game code is GTSE00')
def disc_none(gc): gc.wait(8); gc.expect(gc.alive() and not gc.on_tv().strip(), 'the program does not wait for a disc: ' + gc.on_tv())
def disc_change(gc): gc.see(r'Disc 1\n.*\n\s*mounted 1, file 1: Hello from the disc\n(.*\n)*\s*Change the disc'); gc.wait(1); leave(gc)   # the rest needs a real drive
discs.disc = disc_data.disc = disc_change.disc = DISC
def network(gc): gc.see(r'The address of this console is 192\.168\.1\.21\n\s*HTTP/1\.0 200 OK\n\n<p>It works</p>')
network.web = True
def network_none(gc): gc.see('There is no network', 60)
def memory(gc): at = int(gc.see(r'The memory for levels is at 0x([0-9a-f]{8})')[1], 16); gc.expect(at % 32 == 0 and 0x81000000 < at < 0x81700000, f'the memory is at {at:x}')
def rate(gc): gc.see('60 frames in a second')
def rate_pal(gc): gc.see('50 frames in a second')
rate_pal.region = 'PAL'

def faults(gc):
    text = gc.see('ready for a press', 60) and gc.on_tv()
    for _ in range(14): gc.hold('A'); gc.wait(.15); gc.release('A'); gc.wait(.15)
    gc.see('end of faults', 10); text += gc.on_tv()
    for line in ('K width 320: right 0 wrong 1920 missed 1920', '2J width 320: right 38400 wrong 38400 missed 38400', 'thread without memory 11', ' 0 us later: connected 1, press again 0', 'icon speed 0004, should be 0005', 'second call while writing (1): -1', '12000 us later: connected 1, press again 0'): gc.expect(line in text, f'not true: {line}. The TV shows:\n{text}')
    after, white, red = re.search(r'after 0m (\w+), after 39m (\w+), never reset (\w+)', text).groups(); gc.expect(white != red and (after == red), 'the color codes work in another way')
def volume(gc): gc.see('playing'); gc.wait(.5); top = loud(gc.sound(.5)[0]); gc.expect(top > 7000, f'volume 256 is {top} loud')
def low_resolution(gc): gc.see(r'Lines: 240\b')
def swiss(gc): gc.see('Level: not found'); leave(gc)   # without Swiss. tools/test_swiss.py has the rest
def framebuffer(gc): gc.see('A second wait took 0 fields')
def own_mode(gc):
    gc.wait(2)
    for y, color in ((.05, (200, 0, 0)), (.45, (200, 0, 0)), (.55, (0, 0, 200)), (.95, (0, 0, 200))): is_color(gc, .5, y, color, f'the picture at {y}')

TESTS = {'low-resolution': low_resolution, 'swiss': swiss, 'framebuffer': framebuffer, 'own-mode': own_mode, 'faults': faults, 'volume': volume, 'hello': hello, 'loop': loop, 'loop:pal': loop_pal, 'text': text, 'text:color': text_color, 'time': clock, 'players': players, 'ports:empty': ports_empty, 'buttons': buttons, 'menu': menu, 'rumble': rumble, 'ports': ports, 'list': list_empty, 'save': save, 'save:again': save_again, 'list:files': save_list, 'save:delete': save_delete,
         'save:no-card': save_no_card, 'list:no-card': list_no_card, 'worker': worker, 'worker:stop': worker_stop, 'lock': lock, 'jobs': jobs, 'jobs:stop': jobs_stop, 'claims': claims, 'timed': timed, 'both': both,
         'ball': ball, 'cube': cube, 'sound': sound, 'files': files, 'files:no-card': files_no_card, 'discs': discs, 'discs:none': disc_none, 'disc-data': disc_data, 'disc-change': disc_change, 'disc-data:none': disc_none, 'network': network, 'network:none': network_none, 'memory': memory, 'rate': rate, 'rate:pal': rate_pal}
