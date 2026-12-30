<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/network.h . Do not edit: change the headers, or written/. -->

# network.h

`#include <network.h>`

**Compared with libogc:** 60 new, 10 changed, 1 [no longer there](#not-in-libogc2).

## Functions

### inet_addr

```c
u32 inet_addr(const char *cp);
```

### inet_aton

**New in libogc2**

```c
int inet_aton(const char *cp, struct in_addr *addr);
```

### inet_ntoa

**New in libogc2**

```c
char *inet_ntoa(struct in_addr addr);
```

### inet_ntoa_r

**New in libogc2**

```c
char *inet_ntoa_r(struct in_addr addr, char *buf, int buflen);
```

### if_config

**Changed from libogc**

```c
s32 if_config(char *local_ip, char *netmask, char *gateway, bool use_dhcp);
```

In libogc:

```c
s32 if_config(
    char *local_ip,
    char *netmask,
    char *gateway,
    bool use_dhcp,
    int max_retries
);
```

### if_configex

**Changed from libogc**

```c
s32 if_configex(
    struct in_addr *local_ip,
    struct in_addr *netmask,
    struct in_addr *gateway,
    bool use_dhcp
);
```

In libogc:

```c
s32 if_configex(
    struct in_addr *local_ip,
    struct in_addr *netmask,
    struct in_addr *gateway,
    bool use_dhcp,
    int max_retries
);
```

### if_indextoname

**New in libogc2**

```c
char *if_indextoname(unsigned ifindex, char *ifname);
```

### if_nametoindex

**New in libogc2**

```c
unsigned if_nametoindex(const char *ifname);
```

### net_init

```c
s32 net_init(void);
```

### net_init_async

**Wii only**

```c
s32 net_init_async(netcallback cb, void *usrdata);
```

### net_get_status

**Wii only**

```c
s32 net_get_status(void);
```

### net_wc24cleanup

**Wii only**

```c
void net_wc24cleanup(void);
```

### net_get_mac_address

**Changed from libogc**

```c
s32 net_get_mac_address(u8 mac_buf[6]);
```

In libogc:

```c
s32 net_get_mac_address(void *mac_buf);
```

### net_deinit

```c
void net_deinit(void);
```

### net_gethostip

```c
u32 net_gethostip(void);
```

### net_socket

```c
s32 net_socket(u32 domain, u32 type, u32 protocol);
```

### net_bind

```c
s32 net_bind(s32 s, struct sockaddr *name, socklen_t namelen);
```

### net_listen

```c
s32 net_listen(s32 s, u32 backlog);
```

### net_accept

```c
s32 net_accept(s32 s, struct sockaddr *addr, socklen_t *addrlen);
```

### net_connect

```c
s32 net_connect(s32 s, struct sockaddr *name, socklen_t namelen);
```

### net_write

**Changed from libogc**

```c
s32 net_write(s32 s, const void *data, size_t size);
```

In libogc:

```c
s32 net_write(s32 s, const void *data, s32 size);
```

### net_send

**Changed from libogc**

```c
s32 net_send(s32 s, const void *data, size_t size, u32 flags);
```

In libogc:

```c
s32 net_send(s32 s, const void *data, s32 size, u32 flags);
```

### net_sendto

**Changed from libogc**

```c
s32 net_sendto(
    s32 s,
    const void *data,
    size_t len,
    u32 flags,
    struct sockaddr *to,
    socklen_t tolen
);
```

In libogc:

```c
s32 net_sendto(
    s32 s,
    const void *data,
    s32 len,
    u32 flags,
    struct sockaddr *to,
    socklen_t tolen
);
```

### net_recv

**Changed from libogc**

```c
s32 net_recv(s32 s, void *mem, size_t len, u32 flags);
```

In libogc:

```c
s32 net_recv(s32 s, void *mem, s32 len, u32 flags);
```

### net_recvfrom

**Changed from libogc**

```c
s32 net_recvfrom(
    s32 s,
    void *mem,
    size_t len,
    u32 flags,
    struct sockaddr *from,
    socklen_t *fromlen
);
```

In libogc:

```c
s32 net_recvfrom(
    s32 s,
    void *mem,
    s32 len,
    u32 flags,
    struct sockaddr *from,
    socklen_t *fromlen
);
```

### net_read

**Changed from libogc**

```c
s32 net_read(s32 s, void *mem, size_t len);
```

In libogc:

```c
s32 net_read(s32 s, void *mem, s32 len);
```

### net_close

```c
s32 net_close(s32 s);
```

### net_select

```c
s32 net_select(
    s32 maxfdp1,
    fd_set *readset,
    fd_set *writeset,
    fd_set *exceptset,
    struct timeval *timeout
);
```

### net_getpeername

**New in libogc2**

```c
s32 net_getpeername(s32 s, struct sockaddr *name, socklen_t *namelen);
```

### net_getsockname

```c
s32 net_getsockname(s32 s, struct sockaddr *name, socklen_t *namelen);
```

### net_getsockopt

**Changed from libogc**

```c
s32 net_getsockopt(
    s32 s,
    u32 level,
    u32 optname,
    void *optval,
    socklen_t *optlen
);
```

In libogc:

```c
s32 net_getsockopt(
    s32 s,
    u32 level,
    u32 optname,
    const void *optval,
    socklen_t *optlen
);
```

### net_setsockopt

```c
s32 net_setsockopt(
    s32 s,
    u32 level,
    u32 optname,
    const void *optval,
    socklen_t optlen
);
```

### net_ioctl

```c
s32 net_ioctl(s32 s, u32 cmd, void *argp);
```

### net_fcntl

```c
s32 net_fcntl(s32 s, u32 cmd, u32 flags);
```

### net_poll

```c
s32 net_poll(struct pollsd *sds, s32 nsds, s32 timeout);
```

### net_shutdown

```c
s32 net_shutdown(s32 s, u32 how);
```

### net_gethostbyname

```c
struct hostent *net_gethostbyname(const char *addrString);
```

## Macros

### IPTOS_TOS

```c
#define IPTOS_TOS(tos) ((tos) & IPTOS_TOS_MASK)
```

### IPTOS_PREC

```c
#define IPTOS_PREC(tos) ((tos) & IPTOS_PREC_MASK)
```

### _IO

**New in libogc2**

```c
#define _IO(x, y) (IOC_VOID|((x)<<8)|(y))
```

### _IOR

**New in libogc2**

```c
#define _IOR(x, y, t) (IOC_OUT|(((long)sizeof(t)&IOCPARM_MASK)<<16)|((x)<<8)|(y))
```

### _IOW

**New in libogc2**

```c
#define _IOW(x, y, t) (IOC_IN|(((long)sizeof(t)&IOCPARM_MASK)<<16)|((x)<<8)|(y))
```

### _IOWR

**New in libogc2**

```c
#define _IOWR(x, y, t) (IOC_INOUT|(((long)sizeof(t)&IOCPARM_MASK)<<16)|((x)<<8)|(y))
```

### FD_SET

```c
#define FD_SET(n, p) ((p)->fd_bits[(n)/8] |=  (1 << ((n) & 7)))
```

### FD_CLR

```c
#define FD_CLR(n, p) ((p)->fd_bits[(n)/8] &= ~(1 << ((n) & 7)))
```

### FD_ISSET

```c
#define FD_ISSET(n, p) ((p)->fd_bits[(n)/8] &   (1 << ((n) & 7)))
```

### FD_ZERO

```c
#define FD_ZERO(p) memset((void*)(p),0,sizeof(*(p)))
```

### htons

**New in libogc2**

```c
#define htons(x) (x)
```

### ntohs

**New in libogc2**

```c
#define ntohs(x) (x)
```

### htonl

**New in libogc2**

```c
#define htonl(x) (x)
```

### ntohl

**New in libogc2**

```c
#define ntohl(x) (x)
```

### IP4_ADDR

```c
#define IP4_ADDR(ipaddr, a, b, c, d) (ipaddr)->s_addr = htonl(((u32)(a&0xff)<<24)|((u32)(b&0xff)<<16)|((u32)(c&0xff)<<8)|(u32)(d&0xff))
```

### ip4_addr1

```c
#define ip4_addr1(ipaddr) ((u32)(ntohl((ipaddr)->s_addr) >> 24) & 0xff)
```

### ip4_addr2

```c
#define ip4_addr2(ipaddr) ((u32)(ntohl((ipaddr)->s_addr) >> 16) & 0xff)
```

### ip4_addr3

```c
#define ip4_addr3(ipaddr) ((u32)(ntohl((ipaddr)->s_addr) >> 8) & 0xff)
```

### ip4_addr4

```c
#define ip4_addr4(ipaddr) ((u32)(ntohl((ipaddr)->s_addr)) & 0xff)
```

## Structures

### linger

**New in libogc2**

```c
struct linger {
       int l_onoff;
       int l_linger;
};
```

### fd_set

```c
  typedef struct fd_set {
    u8 fd_bits [(FD_SETSIZE+7)/8];
  } fd_set;
```

### in_addr

**New in libogc2**

```c
struct in_addr {
  u32 s_addr;
};
```

### sockaddr_in

**New in libogc2**

```c
struct sockaddr_in {
  u8 sin_len;
  u8 sin_family;
  u16 sin_port;
  struct in_addr sin_addr;
  s8 sin_zero[8];
};
```

### sockaddr

**New in libogc2**

```c
struct sockaddr {
  u8 sa_len;
  u8 sa_family;
  s8 sa_data[14];
};
```

### arpreq

**New in libogc2**

```c
struct arpreq {
  struct sockaddr arp_pa;
  struct sockaddr arp_ha;
  int arp_flags;
  struct sockaddr arp_netmask;
  char arp_dev[16];
};
```

### hostent

**New in libogc2**

```c
struct hostent {
  char *h_name;
  char **h_aliases;
  u16 h_addrtype;
  u16 h_length;
  char **h_addr_list;
};
```

### pollsd

```c
struct pollsd {
    s32 socket;
    u32 events;
    u32 revents;
};
```

## Types

### netcallback

**Wii only**

```c
typedef s32(* netcallback) (s32 result, void *usrdata);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `INVALID_SOCKET` | `(~0)` |  |
| `SOCKET_ERROR` | `(-1)` |  |
| `SOCK_STREAM` | `1` |  |
| `SOCK_DGRAM` | `2` |  |
| `SOCK_RAW` | `3` |  |
| `SO_DEBUG` | `0x0001 /* turn on debugging info recording */` |  |
| `SO_ACCEPTCONN` | `0x0002 /* socket has had listen() */` |  |
| `SO_REUSEADDR` | `0x0004 /* allow local address reuse */` |  |
| `SO_KEEPALIVE` | `0x0008 /* keep connections alive */` |  |
| `SO_DONTROUTE` | `0x0010 /* just use interface addresses */` |  |
| `SO_BROADCAST` | `0x0020 /* permit sending of broadcast msgs */` |  |
| `SO_USELOOPBACK` | `0x0040 /* bypass hardware when possible */` |  |
| `SO_LINGER` | `0x0080 /* linger on close if data present */` |  |
| `SO_OOBINLINE` | `0x0100 /* leave received OOB data in line */` |  |
| `SO_REUSEPORT` | `0x0200 /* allow local address & port reuse */` |  |
| `SO_DONTLINGER` | `(int)(~SO_LINGER)` |  |
| `SO_SNDBUF` | `0x1001 /* send buffer size */` |  |
| `SO_RCVBUF` | `0x1002 /* receive buffer size */` |  |
| `SO_SNDLOWAT` | `0x1003 /* send low-water mark */` |  |
| `SO_RCVLOWAT` | `0x1004 /* receive low-water mark */` |  |
| `SO_SNDTIMEO` | `0x1005 /* send timeout */` |  |
| `SO_RCVTIMEO` | `0x1006 /* receive timeout */` |  |
| `SO_ERROR` | `0x1007 /* get error status and clear */` |  |
| `SO_TYPE` | `0x1008 /* get socket type */` |  |
| `SO_CONTIMEO` | `0x1009 /* connect timeout */` | New |
| `SO_NO_CHECK` | `0x100a /* don't create UDP checksum */` | New |
| `SOL_SOCKET` | `0xffff /* options for socket level */` | New |
| `AF_UNSPEC` | `0` | New |
| `AF_INET` | `2` | New |
| `PF_INET` | `AF_INET` | New |
| `PF_UNSPEC` | `AF_UNSPEC` | New |
| `IPPROTO_IP` | `0` | New |
| `IPPROTO_TCP` | `6` | New |
| `IPPROTO_UDP` | `17` | New |
| `INADDR_ANY` | `0` | New |
| `INADDR_BROADCAST` | `0xffffffff` | New |
| `MSG_DONTWAIT` | `0x40 /* Nonblocking i/o for this operation only */` | New |
| `IP_TOS` | `1` | New |
| `IP_TTL` | `2` | New |
| `IPTOS_TOS_MASK` | `0x1E` |  |
| `IPTOS_LOWDELAY` | `0x10` |  |
| `IPTOS_THROUGHPUT` | `0x08` |  |
| `IPTOS_RELIABILITY` | `0x04` |  |
| `IPTOS_LOWCOST` | `0x02` |  |
| `IPTOS_MINCOST` | `IPTOS_LOWCOST` |  |
| `IPTOS_PREC_MASK` | `0xe0` |  |
| `IPTOS_PREC_NETCONTROL` | `0xe0` |  |
| `IPTOS_PREC_INTERNETCONTROL` | `0xc0` |  |
| `IPTOS_PREC_CRITIC_ECP` | `0xa0` |  |
| `IPTOS_PREC_FLASHOVERRIDE` | `0x80` |  |
| `IPTOS_PREC_FLASH` | `0x60` |  |
| `IPTOS_PREC_IMMEDIATE` | `0x40` |  |
| `IPTOS_PREC_PRIORITY` | `0x20` |  |
| `IPTOS_PREC_ROUTINE` | `0x00` |  |
| `IOCPARM_MASK` | `0x7f /* parameters must be < 128 bytes */` | New |
| `IOC_VOID` | `0x20000000 /* no parameters */` | New |
| `IOC_OUT` | `0x40000000 /* copy out parameters */` | New |
| `IOC_IN` | `0x80000000 /* copy in parameters */` | New |
| `IOC_INOUT` | `(IOC_IN\|IOC_OUT)` | New |
| `FIONREAD` | `_IOR('f', 127, unsigned long) /* get # bytes to read */` | New |
| `FIONBIO` | `_IOW('f', 126, unsigned long) /* set/clear non-blocking i/o */` | New |
| `SIOCSHIWAT` | `_IOW('s', 0, unsigned long) /* set high watermark */` | New |
| `SIOCGHIWAT` | `_IOR('s', 1, unsigned long) /* get high watermark */` | New |
| `SIOCSLOWAT` | `_IOW('s', 2, unsigned long) /* set low watermark */` | New |
| `SIOCGLOWAT` | `_IOR('s', 3, unsigned long) /* get low watermark */` | New |
| `SIOCATMARK` | `_IOR('s', 7, unsigned long) /* at oob mark? */` | New |
| `SIOCSARP` | `_IOW('i', 30, struct arpreq) /* set arp entry */` | New |
| `SIOCGARP` | `_IOWR('i',31, struct arpreq) /* get arp entry */` | New |
| `SIOCDARP` | `_IOW('i', 32, struct arpreq) /* delete arp entry */` | New |
| `O_NONBLOCK` | `04000U` |  |
| `FD_SETSIZE` | `16` |  |
| `TCP_NODELAY` | `0x01 /* don't delay send to coalesce packets */` |  |
| `TCP_KEEPALIVE` | `0x02 /* send KEEPALIVE probes when idle for pcb->keepalive miliseconds */` |  |
| `socklen_t` | `u32` |  |
| `h_addr` | `h_addr_list[0]` |  |
| `POLLRDNORM` | `0x0001` | New |
| `POLLRDBAND` | `0x0002` | New |
| `POLLPRI` | `0x0004` | New |
| `POLLWRNORM` | `0x0008` | New |
| `POLLWRBAND` | `0x0010` | New |
| `POLLERR` | `0x0020` | New |
| `POLLHUP` | `0x0040` | New |
| `POLLNVAL` | `0x0080` | New |
| `POLLIN` | `(POLLRDNORM\|POLLRDBAND)` | New |
| `POLLOUT` | `POLLWRNORM` | New |

## Not in libogc2

These are in libogc's `network.h`, but not in libogc2.

- `_net_convert_error()`
