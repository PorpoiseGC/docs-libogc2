// The mode that a program gets when the program before it left the TV at 240p.
#include "screen.h"

int main(void)
{
	VIDEO_Init();
	GXRModeObj *before = &TVNtsc240DsVf;
	void *old = MEM_K0_TO_K1(SYS_AllocateFramebuffer(before));
	VIDEO_ClearFrameBuffer(before, old, COLOR_BLACK);
	VIDEO_Configure(before);
	VIDEO_SetNextFramebuffer(old);
	VIDEO_SetBlack(false);
	VIDEO_Flush();
	for (int i = 0; i < 3; i++) VIDEO_WaitVSync();

	start_screen();
	printf("\n\n  Lines: %d\n", VIDEO_GetPreferredMode(NULL)->xfbHeight);
	while (1) VIDEO_WaitVSync();
}
