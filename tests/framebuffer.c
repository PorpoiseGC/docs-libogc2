// The start of a program as the examples of libogc2's author have it.
#include <gccore.h>
#include <stdio.h>

static u32 fields;
static void count(u32 n) { fields++; }

int main(void)
{
	VIDEO_Init();
	VIDEO_SetPostRetraceCallback(count);
	GXRModeObj *mode = VIDEO_GetPreferredMode(NULL);
	void *screen = SYS_AllocateFramebuffer(mode);

	VIDEO_ClearFrameBuffer(mode, screen, COLOR_BLACK);
	CON_Init(screen, 0, 20, mode->fbWidth, mode->xfbHeight - 40, mode->fbWidth * VI_DISPLAY_PIX_SZ);

	VIDEO_Configure(mode);
	VIDEO_SetNextFramebuffer(screen);
	VIDEO_SetBlack(false);
	VIDEO_Flush();
	VIDEO_WaitForFlush();

	u32 before = fields;
	VIDEO_WaitForFlush();
	printf("\n\n  The mode is set. A second wait took %d fields\n", (int)(fields - before));
	while (1) VIDEO_WaitVSync();
}
