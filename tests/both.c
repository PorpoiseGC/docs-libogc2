// Uses every name of both.h, from docs/coming-from-libogc.md. Not an example.
#include "screen.h"
#include "both.h"

static u8 work[CARD_WORKAREA] ATTRIBUTE_ALIGN(32);
static volatile bool reset;
RESET_CALLBACK(on_reset) { reset = true; }

int main(void)
{
	char ip[16], mask[16], gateway[16];
	start_screen();
	SYS_SetResetCallback(on_reset);
	printf("\n  work area %d, result of the network call %d bytes\n", (int)sizeof work, (int)sizeof(NET_CONFIG(ip, mask, gateway)));
	while (SYS_MainLoop() && !reset) VIDEO_WaitVSync();
	return 0;
}
