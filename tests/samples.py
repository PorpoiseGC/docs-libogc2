"""One test for each program in docs/, by name. `save:again` is a second test of the program `save`. See tools/test_samples.py."""
import struct


def leave(gc): gc.hold('START'); gc.ends()
def ready(gc, text): gc.see(text); gc.wait(1)                     # the controller takes a moment to be found


def hello(gc): ready(gc, 'Hello, GameCube! Press START to leave'); leave(gc)


# Controllers
def buttons(gc):
    ready(gc, r'A was pressed 0 times\n\s*B is not held\n\s*Stick:\s+0,\s+0\n\s*Left trigger:\s+0')
    for n in range(1, 4): gc.press('A'); gc.see(f'A was pressed {n} times')
    gc.hold('B'); gc.see('B is held'); gc.release('B'); gc.see('B is not held')
    gc.stick(1, 0); gc.see(r'Stick:\s+([89]\d|1\d\d),\s+0\b'); gc.stick(0, -1); gc.see(r'Stick:\s+0,\s+-([89]\d|1\d\d)')
    gc.stick(.05, 0); gc.see(r'Stick:\s+0,\s+0\b')                # drift
    gc.trigger('L', .5); gc.see(r'Left trigger: 1[123]\d'); gc.trigger('L', 0); gc.see(r'Left trigger:\s+0'); leave(gc)

def menu(gc):
    ready(gc, r'> New game'); gc.press('D_DOWN'); gc.see('> Continue'); gc.stick(0, -1); gc.see('> Options')
    gc.wait(.5); gc.see('> Options'); gc.stick(0, 0); gc.wait(.2)
    gc.press('D_DOWN'); gc.see('> Options')                       # the end of the list
    gc.stick(0, 1); gc.see('> Continue'); gc.wait(.5); gc.see('> Continue')   # one push, one row
    gc.stick(0, 0); gc.press('D_UP'); gc.see('> New game'); leave(gc)

def rumble(gc): ready(gc, 'Rumble: off'); gc.press('A'); gc.see('Rumble: on'); gc.see('Rumble: off'); leave(gc)

def ports(gc): ready(gc, r'Port 1: controller\n\s*Port 2: empty\s*\n\s*Port 3: controller\n\s*Port 4: empty'); leave(gc)
ports.settings = {'SIDevice0': 6, 'SIDevice1': 0, 'SIDevice2': 6, 'SIDevice3': 0}


# Memory cards
def save(gc):
    ready(gc, r'Count: 0\s*\n\s*There is no save yet')
    gc.press('A'); gc.see(r'Count: 1\s*\n\s*Done\.'); gc.wait(.2); gc.press('A'); gc.see(r'Count: 2\s*\n\s*Done\.'); leave(gc)
def save_again(gc):
    f = next(gc.card.rglob('*.gci')).read_bytes(); entry, data = f[:64], f[64:]   # the file as a card manager sees it
    gc.expect(entry[:6] == b'DEMO00' and entry[8:15] == b'counter', f'wrong name or codes: {entry[:40]}')
    icon, icon_format, icon_speed = struct.unpack('>IHH', entry[0x2c:0x34]); blocks, _, comment = struct.unpack('>HHI', entry[0x38:0x40])
    gc.expect((icon, icon_format, icon_speed, blocks, comment) == (64, 2, 3, 1, 0), f'wrong status: {(icon, icon_format, icon_speed, blocks, comment)}')
    gc.expect(data[:8] == b'Counter\0' and data[32:55] == b'How often A was pressed' and len(data) == 8192, 'wrong contents')
    ready(gc, r'Count: 2\s*\n\s*Done\.')
def save_list(gc): ready(gc, r'DEMO\s+counter\s+1 blocks\n\s*\n\s*(\d+) blocks are free'); leave(gc)
def save_delete(gc): ready(gc, 'Count: 2'); gc.press('Y'); gc.see(r'Count: 0\s*\n\s*Done\.'); gc.wait(.2); gc.press('Y'); gc.see('There is no save yet'); leave(gc)
def list_empty(gc): ready(gc, r'^\s*(\d+) blocks are free'); leave(gc)
def save_no_card(gc): ready(gc, 'There is no memory card in Slot A'); gc.press('A'); gc.see(r'Count: 1\s*\n\s*There is no memory card'); leave(gc)
def list_no_card(gc): ready(gc, 'The card in Slot A gives error -3'); leave(gc)
for test in (save, save_again, save_list, save_delete, list_empty): test.card = 'one card'
save_no_card.settings = list_no_card.settings = {'SlotA': 255}


# Threads
def worker(gc):
    gc.see(r'Working\. \d+ frames so far'); gc.see('There are 41538 primes below 500000', 40)
    gc.expect(int(gc.see(r'Working\. (\d+) frames')[1]) > 20, 'the main thread did not go on drawing'); gc.wait(.5); leave(gc)
def worker_stop(gc): ready(gc, 'Working'); leave(gc)              # leaves while the thread still works
def lock(gc): ready(gc, '2 threads counted to 200000'); leave(gc)
def jobs(gc):
    ready(gc, r'asked for: 0\n\s*Jobs done: 0')
    for _ in range(3): gc.press('A', .05)
    gc.see(r'asked for: 3\n\s*Jobs done: [01]'); gc.see(r'asked for: 3\n\s*Jobs done: 3'); leave(gc)
def jobs_stop(gc): ready(gc, 'asked for: 0'); gc.press('A', .05); gc.press('A', .05); leave(gc)

# What the pages say, without a program of its own on a page: tests/claims.c
def claims(gc):
    gc.see('end of claims', 30); text = gc.on_tv()
    for line in ('main priority 64', 'threads 15', 'semaphore over its limit: error', 'timed wait: ETIMEDOUT after 200 ms', 'second mount call works', 'write of 100 bytes: -128', 'read of 100 bytes: -128', 'name of 33: -12'): gc.expect(line in text, f'not true: {line}. The TV shows:\n{text}')

def both(gc): gc.see('work area 40960, result of the network call 4 bytes')

TESTS = {'hello': hello, 'buttons': buttons, 'menu': menu, 'rumble': rumble, 'ports': ports, 'list': list_empty, 'save': save, 'save:again': save_again, 'list:files': save_list, 'save:delete': save_delete,
         'save:no-card': save_no_card, 'list:no-card': list_no_card, 'worker': worker, 'worker:stop': worker_stop, 'lock': lock, 'jobs': jobs, 'jobs:stop': jobs_stop, 'claims': claims, 'both': both}
