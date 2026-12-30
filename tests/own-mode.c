// GX in a mode that the program chooses itself: a red screen with a blue lower half, at 240p.
#include <gccore.h>
#include <malloc.h>
#include <string.h>

int main(void)
{
	VIDEO_Init();
	GXRModeObj *mode = &TVNtsc240Ds;
	void *screen = SYS_AllocateFramebuffer(mode);
	VIDEO_ClearFrameBuffer(mode, screen, COLOR_BLACK);
	VIDEO_Configure(mode);
	VIDEO_SetNextFramebuffer(screen);
	VIDEO_SetBlack(false);
	VIDEO_Flush();
	VIDEO_WaitForFlush();

	void *queue = memalign(32, GX_FIFO_MINSIZE * 4);
	memset(queue, 0, GX_FIFO_MINSIZE * 4);
	GX_Init(queue, GX_FIFO_MINSIZE * 4);
	GX_SetViewport(0, 0, mode->fbWidth, mode->efbHeight, 0, 1);
	GX_SetScissor(0, 0, mode->fbWidth, mode->efbHeight);
	GX_SetDispCopySrc(0, 0, mode->fbWidth, mode->efbHeight);
	GX_SetDispCopyDst(mode->fbWidth, GX_SetDispCopyYScale(GX_GetYScaleFactor(mode->efbHeight, mode->xfbHeight)));
	GX_SetCopyFilter(mode->aa, mode->sample_pattern, GX_TRUE, mode->vfilter);
	GX_SetDispCopyFrame2Field(mode->copy_interlaced);
	GX_SetCopyClear((GXColor){200, 0, 0, 255}, GX_MAX_Z24);
	GX_SetCullMode(GX_CULL_NONE);

	Mtx44 flat;
	guOrtho(flat, 0, 480, 0, 640, 0, 1);
	GX_LoadProjectionMtx(flat, GX_ORTHOGRAPHIC);
	Mtx still;
	guMtxIdentity(still);
	GX_LoadPosMtxImm(still, GX_PNMTX0);
	GX_ClearVtxDesc();
	GX_SetVtxDesc(GX_VA_POS, GX_DIRECT);
	GX_SetVtxDesc(GX_VA_CLR0, GX_DIRECT);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
	GX_SetNumChans(1);
	GX_SetNumTexGens(0);
	GX_SetTevOrder(GX_TEVSTAGE0, GX_TEXCOORDNULL, GX_TEXMAP_NULL, GX_COLOR0A0);
	GX_SetTevOp(GX_TEVSTAGE0, GX_PASSCLR);

	while (1) {
		GX_Begin(GX_QUADS, GX_VTXFMT0, 4);
		for (int i = 0; i < 4; i++) {
			GX_Position2f32(i == 1 || i == 2 ? 640 : 0, i < 2 ? 240 : 480);
			GX_Color4u8(0, 0, 200, 255);
		}
		GX_End();
		GX_CopyDisp(screen, GX_TRUE);
		GX_DrawDone();
		VIDEO_WaitVSync();
	}
}
