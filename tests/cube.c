// cube.c from libogc's docs: it must work with libogc2 too. Not an example here.
#include "graphics.h"

static const s8 corners[8][3] = {
	{ -1, -1, -1 }, { 1, -1, -1 }, { 1, 1, -1 }, { -1, 1, -1 },
	{ -1, -1,  1 }, { 1, -1,  1 }, { 1, 1,  1 }, { -1, 1,  1 },
};
static const u8 sides[6][4] = {
	{ 0, 1, 2, 3 }, { 5, 4, 7, 6 }, { 4, 0, 3, 7 }, { 1, 5, 6, 2 }, { 3, 2, 6, 7 }, { 4, 5, 1, 0 },
};
static const u32 colors[6] = { 0xE4572EFF, 0x17BEBBFF, 0xFFC914FF, 0x2E8B57FF, 0x7D5BA6FF, 0xF2F2F2FF };

static void draw_cube(void)
{
	GX_Begin(GX_QUADS, GX_VTXFMT0, 6 * 4);
	for (int side = 0; side < 6; side++) {
		for (int i = 0; i < 4; i++) {
			const s8 *corner = corners[sides[side][i]];
			GX_Position3f32(corner[0], corner[1], corner[2]);
			GX_Color1u32(colors[side]);
		}
	}
	GX_End();
}

int main(void)
{
	Mtx44 projection;
	Mtx camera, turn, tilt, model, position;
	float angle = 0;

	start_graphics();
	PAD_Init();
	GX_SetCopyClear((GXColor){ 20, 24, 60, 255 }, GX_MAX_Z24);

	guPerspective(projection, 45, 4.0 / 3.0, 0.1, 100);
	GX_LoadProjectionMtx(projection, GX_PERSPECTIVE);

	guVector eye = { 0, 0, 6 }, up = { 0, 1, 0 }, target = { 0, 0, 0 };
	guLookAt(camera, &eye, &up, &target);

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

	while (SYS_MainLoop()) {
		PAD_ScanPads();
		if (PAD_ButtonsDown(0) & PAD_BUTTON_START)
			break;
		angle += 1;

		guMtxRotDeg(turn, 'y', angle);
		guMtxRotDeg(tilt, 'x', 25);
		guMtxConcat(tilt, turn, model);       // first turn, then tilt
		guMtxConcat(camera, model, position); // then see it from the camera
		GX_LoadPosMtxImm(position, GX_PNMTX0);

		GX_SetZMode(GX_TRUE, GX_LEQUAL, GX_TRUE); // near parts cover far ones
		draw_cube();
		show_frame();
	}
	return 0;
}
