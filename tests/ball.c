// ball.c from libogc's docs: it must work with libogc2 too. Not an example here.
#include "graphics.h"

static void draw_flat(void)
{
	Mtx44 projection;
	Mtx position;

	// x goes from 0 to 640, and y from 0 at the top to 480.
	guOrtho(projection, 0, 480, 0, 640, 0, 2);
	GX_LoadProjectionMtx(projection, GX_ORTHOGRAPHIC);
	guMtxTrans(position, 0, 0, -1);
	GX_LoadPosMtxImm(position, GX_PNMTX0);

	// What is drawn later covers what was drawn before.
	GX_SetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
	GX_SetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
}

static void draw_rectangle(float x, float y, float width, float height, u32 color)
{
	GX_ClearVtxDesc();
	GX_SetVtxDesc(GX_VA_POS, GX_DIRECT);
	GX_SetVtxDesc(GX_VA_CLR0, GX_DIRECT);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
	GX_SetNumChans(1);
	GX_SetNumTexGens(0);
	GX_SetNumTevStages(1);
	GX_SetTevOrder(GX_TEVSTAGE0, GX_TEXCOORDNULL, GX_TEXMAP_NULL, GX_COLOR0A0);
	GX_SetTevOp(GX_TEVSTAGE0, GX_PASSCLR);

	GX_Begin(GX_QUADS, GX_VTXFMT0, 4);
	GX_Position3f32(x, y, 0);                  GX_Color1u32(color);
	GX_Position3f32(x + width, y, 0);          GX_Color1u32(color);
	GX_Position3f32(x + width, y + height, 0); GX_Color1u32(color);
	GX_Position3f32(x, y + height, 0);         GX_Color1u32(color);
	GX_End();
}

static void draw_image(GXTexObj *image, float x, float y, float width, float height)
{
	GX_LoadTexObj(image, GX_TEXMAP0);

	GX_ClearVtxDesc();
	GX_SetVtxDesc(GX_VA_POS, GX_DIRECT);
	GX_SetVtxDesc(GX_VA_TEX0, GX_DIRECT);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
	GX_SetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
	GX_SetNumChans(0);
	GX_SetNumTexGens(1);
	GX_SetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
	GX_SetNumTevStages(1);
	GX_SetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLORNULL);
	GX_SetTevOp(GX_TEVSTAGE0, GX_REPLACE);

	GX_Begin(GX_QUADS, GX_VTXFMT0, 4);
	GX_Position3f32(x, y, 0);                  GX_TexCoord2f32(0, 0);
	GX_Position3f32(x + width, y, 0);          GX_TexCoord2f32(1, 0);
	GX_Position3f32(x + width, y + height, 0); GX_TexCoord2f32(1, 1);
	GX_Position3f32(x, y + height, 0);         GX_TexCoord2f32(0, 1);
	GX_End();
}

// The texture format stores blocks of 4 by 4 pixels, one after the other.
static u16 pixels[32 * 32] ATTRIBUTE_ALIGN(32);

static void set_pixel(int x, int y, u16 color)
{
	pixels[(y & ~3) * 32 + (x & ~3) * 4 + (y & 3) * 4 + (x & 3)] = color;
}

// A yellow ball. Color 0 is transparent.
static void draw_ball(void)
{
	for (int y = 0; y < 32; y++) {
		for (int x = 0; x < 32; x++) {
			int dx = 2 * x - 31, dy = 2 * y - 31;
			set_pixel(x, y, dx * dx + dy * dy < 31 * 31 ? 0x8000 | 31 << 10 | 26 << 5 | 6 : 0);
		}
	}
}

int main(void)
{
	GXTexObj ball;
	float x = 304, y = 224;

	start_graphics();
	PAD_Init();
	GX_SetCopyClear((GXColor){ 20, 24, 60, 255 }, GX_MAX_Z24);

	draw_ball();
	DCFlushRange(pixels, sizeof pixels);
	GX_InitTexObj(&ball, pixels, 32, 32, GX_TF_RGB5A3, GX_CLAMP, GX_CLAMP, GX_FALSE);
	GX_InvalidateTexAll();

	while (SYS_MainLoop()) {
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
		x += PAD_StickX(0) / 20;
		y -= PAD_StickY(0) / 20;

		draw_flat();
		draw_rectangle(0, 400, 640, 80, 0x2E8B57FF);
		draw_image(&ball, x, y, 32, 32);
		show_frame();
	}
	return 0;
}
