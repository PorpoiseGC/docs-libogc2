// A test program with the examples of docs/network.md. tools/test_samples.py checks that each example there is in a program like this one.
#include "screen.h"
#include <network.h>
#include <string.h>

static char ip[16], mask[16], gateway[16];

static s32 connect_to(const char *name, u16 port)
{
	struct hostent *host = net_gethostbyname(name);
	if (!host)
		return -1;

	struct sockaddr_in address;
	memset(&address, 0, sizeof address);
	address.sin_family = AF_INET;
	address.sin_port = htons(port);
	memcpy(&address.sin_addr, host->h_addr_list[0], sizeof address.sin_addr);

	s32 connection = net_socket(AF_INET, SOCK_STREAM, IPPROTO_IP);
	if (connection < 0)
		return connection;

	s32 result = net_connect(connection, (struct sockaddr *)&address, sizeof address);
	if (result < 0) {
		net_close(connection);
		return result;
	}
	return connection;
}

static bool send_all(s32 connection, const char *data, int length)
{
	while (length > 0) {
		s32 sent = net_send(connection, data, length, 0);
		if (sent <= 0)
			return false;
		data += sent;
		length -= sent;
	}
	return true;
}

static void load_page(void)
{
	static const char request[] = "GET / HTTP/1.0\r\nHost: example.com\r\n\r\n";
	char part[512];
	s32 length;

	s32 connection = connect_to("example.com", 80);
	if (connection < 0) {
		printf("  No connection: error %d\n", (int)connection);
		return;
	}
	if (send_all(connection, request, sizeof request - 1)) {
		while ((length = net_recv(connection, part, sizeof part, 0)) > 0)
			printf("%.*s", (int)length, part);
	}
	net_close(connection);
}

int main(void)
{
	start_screen();
	printf("\n\n");

	if (if_config(ip, mask, gateway, true) < 0)
		printf("  There is no network\n");
	else
		printf("  The address of this console is %s\n", ip);
	load_page();

	while (SYS_MainLoop())
		VIDEO_WaitVSync();
	return 0;
}
