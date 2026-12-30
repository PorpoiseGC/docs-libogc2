// A test program with the examples of docs/memory.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"

#define LEVEL_SIZE (1024 * 1024)

int main(void)
{
	start_screen();
	printf("\n\n");

	void *level = SYS_AllocArenaMem1Hi(LEVEL_SIZE, 32);
	if (!level)
		printf("  There is not enough memory\n");
	else
		printf("  The memory for levels is at %p\n", level);

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
