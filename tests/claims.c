// Checks what the pages in docs/ say about the library. Not an example.
#include "screen.h"
#include <errno.h>
#include <malloc.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <ogc/cond.h>
#include <ogc/lwp_watchdog.h>
#define WORK_SIZE CARD_WORKAREA

static u8 work[WORK_SIZE] ATTRIBUTE_ALIGN(32), sector[8192] ATTRIBUTE_ALIGN(32);
static void cards(void)
{
	s32 mb, size; card_file file;
	CARD_Init("DEMO", "00");
	while (CARD_ProbeEx(CARD_SLOTA, &mb, &size) == CARD_ERROR_BUSY) VIDEO_WaitVSync();
	CARD_Mount(CARD_SLOTA, work, NULL); CARD_Unmount(CARD_SLOTA);
	printf("  second mount call %s\n", CARD_Mount(CARD_SLOTA, work, NULL) == 0 ? "works" : "fails");
	CARD_Create(CARD_SLOTA, "claims", size, &file);
	printf("  write of 100 bytes: %d\n", (int)CARD_Write(&file, sector, 100, 0));
	printf("  read of 100 bytes: %d\n", (int)CARD_Read(&file, sector, 100, 0));
	printf("  name of 33: %d\n", (int)CARD_Create(CARD_SLOTA, "123456789012345678901234567890123", size, &file));
	CARD_Unmount(CARD_SLOTA);
}

static void timed(void)
{
	cond_t cond; mutex_t mutex; struct timespec limit = { 0, 200 * 1000 * 1000 };
	LWP_CondInit(&cond); LWP_MutexInit(&mutex, false); LWP_MutexLock(mutex);
	u64 start = gettime(); s32 result = LWP_CondTimedWait(cond, mutex, &limit); int ms = ticks_to_millisecs(gettime() - start);
	LWP_MutexUnlock(mutex);
	printf("  timed wait: %s after %d ms\n", result == ETIMEDOUT ? "ETIMEDOUT" : "other", ms / 10 * 10);
}

static void *sleeper(void *queue) { LWP_ThreadSleep(*(lwpq_t *)queue); return NULL; }

static mqbox_t box; static volatile int sent;
static void *sender(void *unused) { for (int i = 0; i < 2; i++) { MQ_Send(box, (mqmsg_t)"job", MQ_MSG_BLOCK); sent++; } return NULL; }
static void queues(void)
{
	lwp_t thread; mqmsg_t message; MQ_Init(&box, 1); LWP_CreateThread(&thread, sender, NULL, NULL, 0, 80); usleep(50 * 1000);
	int before = sent; MQ_Receive(box, &message, MQ_MSG_BLOCK); LWP_JoinThread(thread, NULL);
	printf("  full queue: sent %d, then %d\n", before, sent);
	struct timespec limit = { 0, 100 * 1000 * 1000 }; printf("  timed send: %s\n", MQ_TimedSend(box, (mqmsg_t)"job", &limit) ? "sent" : "gave up");
}

int main(void)
{
	start_screen();
	printf("\n  main priority %d\n", (int)LWP_GetThreadPriority(LWP_GetSelf()));

	lwp_t threads[40]; int n = 0; lwpq_t queue; LWP_InitQueue(&queue);
	while (n < 40 && LWP_CreateThread(&threads[n], sleeper, &queue, NULL, 0, 50) == 0) n++;
	usleep(50 * 1000); printf("  threads %d\n", n + 1);
	LWP_ThreadBroadcast(queue); for (int i = 0; i < n; i++) LWP_JoinThread(threads[i], NULL);

	sem_t sem; LWP_SemInit(&sem, 0, 1); LWP_SemPost(sem);
	printf("  semaphore over its limit: %s\n", LWP_SemPost(sem) != 0 ? "error" : "accepted");
	timed(); queues(); cards();
	printf("  end of claims\n");
	while (SYS_MainLoop()) VIDEO_WaitVSync();
	return 0;
}
