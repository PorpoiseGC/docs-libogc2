// graphics.h from libogc's docs: it must work with libogc2 too. Not an example here.
#include <gccore.h>
#include <malloc.h>
#include <string.h>

// One framebuffer is on the TV while you draw into the other.
static GXRModeObj *mode;
static void *framebuffers[2];
static int next;

static void start_graphics(void)
{
	VIDEO_Init();
	mode = VIDEO_GetPreferredMode(NULL);
	for (int i = 0; i < 2; i++) {
		framebuffers[i] = MEM_K0_TO_K1(SYS_AllocateFramebuffer(mode));
		VIDEO_ClearFrameBuffer(mode, framebuffers[i], COLOR_BLACK);
	}
	VIDEO_Configure(mode);
	VIDEO_SetNextFramebuffer(framebuffers[0]);
	VIDEO_SetBlack(false);
	VIDEO_Flush();
	VIDEO_WaitVSync();
	next = 1;

	// The queue of commands for the graphics chip.
	void *queue = memalign(32, GX_FIFO_MINSIZE * 4);
	memset(queue, 0, GX_FIFO_MINSIZE * 4);
	GX_Init(queue, GX_FIFO_MINSIZE * 4);

	// Draw on the whole screen, and copy all of it to the TV.
	GX_SetViewport(0, 0, mode->fbWidth, mode->efbHeight, 0, 1);
	GX_SetScissor(0, 0, mode->fbWidth, mode->efbHeight);
	GX_SetDispCopySrc(0, 0, mode->fbWidth, mode->efbHeight);
	GX_SetDispCopyDst(mode->fbWidth, GX_SetDispCopyYScale(GX_GetYScaleFactor(mode->efbHeight, mode->xfbHeight)));
	GX_SetCopyFilter(mode->aa, mode->sample_pattern, GX_TRUE, mode->vfilter);
	GX_SetFieldMode(mode->field_rendering, mode->viHeight == 2 * mode->xfbHeight ? GX_ENABLE : GX_DISABLE);
	GX_SetCullMode(GX_CULL_NONE);
}

static void show_frame(void)
{
	GX_SetZMode(GX_TRUE, GX_LEQUAL, GX_TRUE); // or the depths of this frame stay
	GX_CopyDisp(framebuffers[next], GX_TRUE);     // GX_TRUE also clears for the next frame
	GX_DrawDone();

	VIDEO_SetNextFramebuffer(framebuffers[next]);
	VIDEO_Flush();
	VIDEO_WaitVSync();
	next ^= 1;
}
