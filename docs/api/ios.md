<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/ios.h . Do not edit: change the headers, or written/. -->

# ogc/ios.h

`#include <ogc/ios.h>`

**Wii only**

**Compared with libogc:** no differences.

## Functions

### __IOS_InitializeSubsystems

**Wii only**

```c
s32 __IOS_InitializeSubsystems(void);
```

### __IOS_ShutdownSubsystems

**Wii only**

```c
s32 __IOS_ShutdownSubsystems(void);
```

### __IOS_LoadStartupIOS

**Wii only**

```c
s32 __IOS_LoadStartupIOS(void);
```

### __IOS_LaunchNewIOS

**Wii only**

```c
s32 __IOS_LaunchNewIOS(int version);
```

### IOS_GetPreferredVersion

**Wii only**

```c
s32 IOS_GetPreferredVersion(void);
```

### IOS_ReloadIOS

**Wii only**

```c
s32 IOS_ReloadIOS(int version);
```

### IOS_GetVersion

**Wii only**

```c
s32 IOS_GetVersion(void);
```

### IOS_GetRevision

**Wii only**

```c
s32 IOS_GetRevision(void);
```

### IOS_GetRevisionMajor

**Wii only**

```c
s32 IOS_GetRevisionMajor(void);
```

### IOS_GetRevisionMinor

**Wii only**

```c
s32 IOS_GetRevisionMinor(void);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `IOS_EINVAL` | `-0x3004` | Wii only |
| `IOS_EBADVERSION` | `-0x3100` | Wii only |
| `IOS_ETOOMANYVIEWS` | `-0x3101` | Wii only |
| `IOS_EMISMATCH` | `-0x3102` | Wii only |
