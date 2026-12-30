# Network

What is different from [Network in libogc](https://gamecube.guide/libogc/network/): more adapters, one argument less, and only the `net_` functions.

## Get an address

[`if_config`](api/network.md#if_config) does not take a number of tries:

```diff
-	if (if_config(ip, mask, gateway, true, 20) < 0)
+	if (if_config(ip, mask, gateway, true) < 0)
```

The examples for libogc need no other change.

## More adapters

Besides the Broadband Adapter, libogc2 works with adapters that use the chips W5500, W6100, W6300 and ENC28J60. [`if_config`](api/network.md#if_config) tries each one, so your program does not have to know which it is.

## Use the net_ functions

There are no standard sockets, such as `socket` and `send` in `sys/socket.h`. [`network.h`](api/network.md) has all the types and constants.
