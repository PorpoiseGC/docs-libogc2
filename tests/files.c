// The examples of libogc's docs/files.md: they must work with libogc2 too. Not an example here.
#include "screen.h"
#include <dirent.h>
#include <errno.h>
#include <fat.h>
#include <malloc.h>
#include <string.h>

static void *load_file(const char *path, size_t *size)
{
	FILE *file = fopen(path, "rb");
	if (!file)
		return NULL;

	fseek(file, 0, SEEK_END);
	*size = ftell(file);
	rewind(file);

	void *data = memalign(32, *size);
	if (data && fread(data, 1, *size, file) != *size) {
		free(data);
		data = NULL;
	}
	fclose(file);
	return data;
}

static bool save_file(const char *path, const void *data, size_t size)
{
	FILE *file = fopen(path, "wb");
	if (!file)
		return false;
	bool written = fwrite(data, 1, size, file) == size;
	return fclose(file) == 0 && written;
}

static void list_folder(const char *path)
{
	DIR *folder = opendir(path);
	if (!folder)
		return;
	struct dirent *entry;
	while ((entry = readdir(folder)))
		printf("  %s%s\n", entry->d_name, entry->d_type == DT_DIR ? "/" : "");
	closedir(folder);
}

int main(void)
{
	size_t size;

	start_screen();
	printf("\n\n");

	if (!fatInitDefault()) {
		printf("  There is no SD card\n");
	} else {
		if (!save_file("sd:/hello.txt", "Hello", 5))
			printf("  Not saved: %s\n", strerror(errno));
		char *text = load_file("sd:/hello.txt", &size);
		if (text)
			printf("  %.*s\n", (int)size, text);
		free(text);
		list_folder("sd:/");
	}

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
