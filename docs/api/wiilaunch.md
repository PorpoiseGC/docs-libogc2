<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/wiilaunch.h . Do not edit: change the headers, or written/. -->

# ogc/wiilaunch.h

`#include <ogc/wiilaunch.h>`

**Wii only**

**Compared with libogc:** no differences.

## Functions

### WII_Initialize

**Wii only**

```c
s32 WII_Initialize(void);
```

### WII_ReturnToMenu

**Wii only**

```c
s32 WII_ReturnToMenu(void);
```

### WII_ReturnToSettings

**Wii only**

```c
s32 WII_ReturnToSettings(void);
```

### WII_ReturnToSettingsPage

**Wii only**

```c
s32 WII_ReturnToSettingsPage(const char *page);
```

### WII_LaunchTitle

**Wii only**

```c
s32 WII_LaunchTitle(u64 titleID);
```

### WII_LaunchTitleWithArgs

**Wii only**

```c
s32 WII_LaunchTitleWithArgs(u64 titleID, int launchcode, ...);
```

### WII_OpenURL

**Wii only**

```c
s32 WII_OpenURL(const char *url);
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `WII_ENOTINIT` | `-0x9001` | Wii only |
| `WII_EINTERNAL` | `-0x9002` | Wii only |
| `WII_ECHECKSUM` | `-0x9003` | Wii only |
| `WII_EINSTALL` | `-0x9004` | Wii only |
| `WII_E2BIG` | `-0x9005` | Wii only |
| `SETTINGS_CALENDAR` | `"Calendar/Calendar_index.html"` | Wii only |
| `SETTINGS_DISPLAY` | `"Display/Display_index.html"` | Wii only |
| `SETTINGS_SOUND` | `"Sound/Sound_index.html"` | Wii only |
| `SETTINGS_PARENTAL` | `"Parental_Control/Parental_Control_index.html"` | Wii only |
| `SETTINGS_INTERNET` | `"Internet/Internet_index.html"` | Wii only |
| `SETTINGS_WC24` | `"WiiConnect24/Wiiconnect24_index.html"` | Wii only |
| `SETTINGS_UPDATE` | `"Update/Update_index.html"` | Wii only |
