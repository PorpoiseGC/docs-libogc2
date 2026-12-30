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

TESTS = {'hello': hello, 'loop': loop, 'loop:pal': loop_pal, 'text': text, 'text:color': text_color, 'time': clock, 'players': players, 'ports:empty': ports_empty, 'buttons': buttons, 'menu': menu, 'rumble': rumble, 'ports': ports, 'list': list_empty, 'save': save, 'save:again': save_again, 'list:files': save_list, 'save:delete': save_delete,
         'save:no-card': save_no_card, 'list:no-card': list_no_card, 'worker': worker, 'worker:stop': worker_stop, 'lock': lock, 'jobs': jobs, 'jobs:stop': jobs_stop, 'claims': claims, 'timed': timed, 'both': both}
