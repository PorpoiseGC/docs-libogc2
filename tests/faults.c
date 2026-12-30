// Shows what the pages say about unexpected behaviour. Not an example.
#include "screen.h"
#include <string.h>
#include <ogc/libversion.h>
#include <malloc.h>
#include <unistd.h>
#include <errno.h>
#include <ogc/lwp.h>
#include <ogc/lwp_watchdog.h>
#ifdef _LIBOGC2_REVISION_
#define NEW 1
#define CARD_WORKAREA_SIZE CARD_WORKAREA
#define BASE 0
#else
#define NEW 0
#define BASE 1
#endif
static u32 buffer[480][320] ATTRIBUTE_ALIGN(32);
static char report[2000]; static int len;
#define SAY(...) len += snprintf(report + len, sizeof report - len, __VA_ARGS__)
static u8 work[CARD_WORKAREA_SIZE] ATTRIBUTE_ALIGN(32), data[8192] ATTRIBUTE_ALIGN(32);
static volatile int writing, wrote = 99;
static card_file file;
static void *writer(void *x) { writing = 1; wrote = CARD_Write(&file, data, 8192, 0); writing = 0; return NULL; }
static void *sleeper(void *x) { return NULL; }
static void clear(const char *text, int width, int r0, int r1, int c0, const char *name)
{
	int right = 0, wrong = 0, missed = 0;
	CON_Init(buffer, 0, 0, width, 480, 1280);
	for (int y = 0; y < 480; y++) for (int x = 0; x < 320; x++) buffer[y][x] = 0x11111111;
	fputs(text, stdout);
	for (int y = 0; y < 480; y++) for (int x = 0; x < 320; x++) { bool want = y >= r0 * 16 && y < r1 * 16 && x >= c0 * 4 && x < width / 2, c = buffer[y][x] != 0x11111111; right += want && c; wrong += !want && c; missed += want && !c; }
	SAY("  %s width %d: right %d wrong %d missed %d\n", name, width, right, wrong, missed);
}
static u32 text_color(const char *reset)
{
	u32 top = 0; CON_Init(buffer, 0, 0, 640, 480, 1280); printf("\x1b[31;1mX%s\x1b[%d;%dH#", reset, 3 + BASE, BASE);
	for (int y = 48; y < 64; y++) for (int x = 0; x < 4; x++) if ((buffer[y][x] >> 24) > (top >> 24)) top = buffer[y][x];
	return top;
}
int main(void)
{
	lwp_t t; mutex_t m; card_stat st;
	start_screen(); PAD_Init();
	clear("\x1b[5;10H\x1b[K", 320, 5 - BASE, 6 - BASE, 10 - BASE, "K"); clear("\x1b[2J", 320, 0, 30, 0, "2J");
	SAY("  after 0m %08x, after 39m %08x, never reset %08x\n", (unsigned)text_color("\x1b[0m"), (unsigned)text_color("\x1b[39m"), (unsigned)text_color(""));
	memset(&st, 0, sizeof st); st.icon_fmt = 0; st.icon_speed = CARD_SPEED_FAST; CARD_SetIconSpeed(&st, 1, CARD_SPEED_FAST);
	SAY("  icon speed %04x, should be %04x\n", st.icon_speed, CARD_SPEED_FAST | CARD_SPEED_FAST << 2);
	int r = LWP_CreateThread(&t, sleeper, NULL, NULL, 0x7ffffff0, 50); SAY("  thread without memory %d", r);
	LWP_MutexInit(&m, false); LWP_MutexLock(m); SAY(", trylock %d\n", (int)LWP_MutexTryLock(m));
	CARD_Init("DEMO", "00"); while (CARD_ProbeEx(0, NULL, NULL) == CARD_ERROR_BUSY) VIDEO_WaitVSync();
	int mounted = CARD_Mount(0, work, NULL), made = CARD_Create(0, "faults", 8192, &file);
	LWP_CreateThread(&t, writer, NULL, NULL, 0, 60); while (!writing) usleep(100);
	card_file other; int second = CARD_Open(0, "faults", &other); SAY("  card %d %d, second call while writing (%d): %d", mounted, made, writing, second);
	LWP_JoinThread(t, NULL); SAY(", write %d\n", wrote); CARD_Unmount(0);
	start_screen(); printf("\n%s  ready for a press\n", report);
	// A press: scan again after some microseconds, and say if the press is still reported.
	static const int waits[] = { 0, 200, 1000, 3000, 6000, 9000, 12000 }; len = 0;
	for (int i = 0; i < 7; i++) {
		int again, scan;
		do { VIDEO_WaitVSync(); PAD_ScanPads(); } while (PAD_ButtonsHeld(0) & PAD_BUTTON_A);
		do { VIDEO_WaitVSync(); PAD_ScanPads(); } while (!(PAD_ButtonsDown(0) & PAD_BUTTON_A));
		usleep(waits[i]); scan = PAD_ScanPads(); again = (PAD_ButtonsDown(0) & PAD_BUTTON_A) != 0;
		SAY("  %d us later: connected %d, press again %d\n", waits[i], scan & 1, again);
	}
	printf("%s  end of faults\n", report);
	while (1) VIDEO_WaitVSync();
	return 0;
}
