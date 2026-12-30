#include <gccore.h>
#include <stdio.h>

static void start_screen(void)
{
	VIDEO_Init();
	GXRModeObj *mode = VIDEO_GetPreferredMode(NULL);
	void *screen = MEM_K0_TO_K1(SYS_AllocateFramebuffer(mode));

	VIDEO_ClearFrameBuffer(mode, screen, COLOR_BLACK);
	CON_Init(screen, 0, 20, mode->fbWidth, mode->xfbHeight - 40, mode->fbWidth * VI_DISPLAY_PIX_SZ);

	VIDEO_Configure(mode);
	VIDEO_SetNextFramebuffer(screen);
	VIDEO_SetBlack(false);
	VIDEO_Flush();
	VIDEO_WaitVSync();
}
