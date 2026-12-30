# Network

What is different from [Network in libogc](https://gamecube.guide/libogc/network/): more adapters, one argument less, and only the `net_` functions.

## Get an address

[`if_config`](api/network.md#if_config) does not take a number of tries:

```diff
-	if (if_config(ip, mask, gateway, true, 20) < 0)
+	if (if_config(ip, mask, gateway, true) < 0)
```

This is the only change that the examples for libogc need.

## More adapters

Besides the Broadband Adapter, libogc2 works with adapters that use the chips W5500, W6100, W6300 and ENC28J60. [`if_config`](api/network.md#if_config) tries each one, so your program does not have to know which it is.

## Use the net_ functions

There are no standard sockets, such as `socket` and `send` in `sys/socket.h`. [`network.h`](api/network.md) has all the types and constants.

## Use a connection in one thread

Do not call [`net_recv`](api/network.md#net_recv) and [`net_send`](api/network.md#net_send) for the same connection from two threads at once. One can get the answer meant for the other. Protect both calls with [a mutex](https://gamecube.guide/libogc/threads/#share-data), and pass [`MSG_DONTWAIT`](api/network.md#other-constants) to [`net_recv`](api/network.md#net_recv), so that it does not keep the mutex while it waits. It returns `-EWOULDBLOCK` when nothing has arrived.
