<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/wiiuse/wiiuse.h . Do not edit: change the headers, or written/. -->

# wiiuse/wiiuse.h

`#include <wiiuse/wiiuse.h>`

**Compared with libogc:** 1 new, 50 changed, 11 [no longer there](#not-in-libogc2).

## Functions

### wiiuse_version

```c
WIIUSE_EXPORT const char *wiiuse_version(void);
```

### wiiuse_register

**New in libogc2**

```c
WIIUSE_EXPORT int wiiuse_register(struct wiimote_listen_t *wml, struct bd_addr *bdaddr, struct wiimote_t *(*)(struct bd_addr *bdaddr) assign_cb);
```

### wiiuse_init

```c
WIIUSE_EXPORT struct wiimote_t **wiiuse_init(
    int wiimotes,
    wii_event_cb event_cb
);
```

### wiiuse_sensorbar_enable

```c
WIIUSE_EXPORT void wiiuse_sensorbar_enable(int enable);
```

### wiiuse_disconnected

```c
WIIUSE_EXPORT void wiiuse_disconnected(struct wiimote_t *wm);
```

### wiiuse_cleanup

```c
WIIUSE_EXPORT void wiiuse_cleanup(struct wiimote_t **wm, int wiimotes);
```

### wiiuse_rumble

```c
WIIUSE_EXPORT void wiiuse_rumble(struct wiimote_t *wm, int status);
```

### wiiuse_toggle_rumble

```c
WIIUSE_EXPORT void wiiuse_toggle_rumble(struct wiimote_t *wm);
```

### wiiuse_set_leds

```c
WIIUSE_EXPORT void wiiuse_set_leds(
    struct wiimote_t *wm,
    int leds,
    cmd_blk_cb cb
);
```

### wiiuse_motion_sensing

```c
WIIUSE_EXPORT void wiiuse_motion_sensing(struct wiimote_t *wm, int status);
```

### wiiuse_read_data

```c
WIIUSE_EXPORT int wiiuse_read_data(
    struct wiimote_t *wm,
    ubyte *buffer,
    unsigned int offset,
    unsigned short len,
    cmd_blk_cb cb
);
```

### wiiuse_write_data

```c
WIIUSE_EXPORT int wiiuse_write_data(
    struct wiimote_t *wm,
    unsigned int addr,
    ubyte *data,
    ubyte len,
    cmd_blk_cb cb
);
```

### wiiuse_status

```c
WIIUSE_EXPORT void wiiuse_status(struct wiimote_t *wm, cmd_blk_cb cb);
```

### wiiuse_get_by_id

```c
WIIUSE_EXPORT struct wiimote_t *wiiuse_get_by_id(
    struct wiimote_t **wm,
    int wiimotes,
    int unid
);
```

### wiiuse_set_flags

```c
WIIUSE_EXPORT int wiiuse_set_flags(
    struct wiimote_t *wm,
    int enable,
    int disable
);
```

### wiiuse_set_smooth_alpha

```c
WIIUSE_EXPORT float wiiuse_set_smooth_alpha(
    struct wiimote_t *wm,
    float alpha
);
```

### wiiuse_set_bluetooth_stack

```c
WIIUSE_EXPORT void wiiuse_set_bluetooth_stack(
    struct wiimote_t **wm,
    int wiimotes,
    enum win_bt_stack_t type
);
```

### wiiuse_resync

```c
WIIUSE_EXPORT void wiiuse_resync(struct wiimote_t *wm);
```

### wiiuse_set_timeout

```c
WIIUSE_EXPORT void wiiuse_set_timeout(
    struct wiimote_t **wm,
    int wiimotes,
    ubyte normal_timeout,
    ubyte exp_timeout
);
```

### wiiuse_write_streamdata

```c
WIIUSE_EXPORT int wiiuse_write_streamdata(
    struct wiimote_t *wm,
    ubyte *data,
    ubyte len,
    cmd_blk_cb cb
);
```

### wiiuse_find

```c
WIIUSE_EXPORT int wiiuse_find(
    struct wiimote_t **wm,
    int max_wiimotes,
    int timeout
);
```

### wiiuse_connect

**Changed from libogc**

```c
WIIUSE_EXPORT int wiiuse_connect(struct wiimote_t **wm, int wiimotes);
```

In libogc:

```c
WIIUSE_EXPORT int wiiuse_connect(struct wiimote_listen_t *wml, struct bd_addr *bdaddr, const u8 *name, struct wiimote_t *(*)(wiimote_listen *wml, u8 err) assign_cb);
```

### wiiuse_disconnect

```c
WIIUSE_EXPORT void wiiuse_disconnect(struct wiimote_t *wm);
```

### wiiuse_poll

```c
WIIUSE_EXPORT int wiiuse_poll(struct wiimote_t **wm, int wiimotes);
```

### wiiuse_set_ir_mode

```c
WIIUSE_EXPORT void wiiuse_set_ir_mode(struct wiimote_t *wm);
```

### wiiuse_set_ir

```c
WIIUSE_EXPORT void wiiuse_set_ir(struct wiimote_t *wm, int status);
```

### wiiuse_set_ir_vres

```c
WIIUSE_EXPORT void wiiuse_set_ir_vres(
    struct wiimote_t *wm,
    unsigned int x,
    unsigned int y
);
```

### wiiuse_set_ir_position

```c
WIIUSE_EXPORT void wiiuse_set_ir_position(
    struct wiimote_t *wm,
    enum ir_position_t pos
);
```

### wiiuse_set_aspect_ratio

```c
WIIUSE_EXPORT void wiiuse_set_aspect_ratio(
    struct wiimote_t *wm,
    enum aspect_t aspect
);
```

### wiiuse_set_ir_sensitivity

```c
WIIUSE_EXPORT void wiiuse_set_ir_sensitivity(
    struct wiimote_t *wm,
    int level
);
```

### wiiuse_set_motion_plus

```c
WIIUSE_EXPORT void wiiuse_set_motion_plus(struct wiimote_t *wm, int status);
```

### wiiuse_set_speaker

```c
WIIUSE_EXPORT void wiiuse_set_speaker(struct wiimote_t *wm, int status);
```

## Macros

### IS_PRESSED

```c
#define IS_PRESSED(dev, button) ((dev->btns & button) == button)
```

Check if a button is pressed.

| Parameter | Meaning |
| --- | --- |
| `dev` | Pointer to a [`wiimote_t`](#wiimote) or expansion structure. |
| `button` | The button you are interested in. |

**Returns** 1 if the button is pressed, 0 if not.

### IS_HELD

```c
#define IS_HELD(dev, button) ((dev->btns_held & button) == button)
```

Check if a button is being held.

| Parameter | Meaning |
| --- | --- |
| `dev` | Pointer to a [`wiimote_t`](#wiimote) or expansion structure. |
| `button` | The button you are interested in. |

**Returns** 1 if the button is held, 0 if not.

### IS_RELEASED

```c
#define IS_RELEASED(dev, button) ((dev->btns_released & button) == button)
```

Check if a button is released on this event.

This does not mean the button is not pressed, it means this button was just now released.

| Parameter | Meaning |
| --- | --- |
| `dev` | Pointer to a [`wiimote_t`](#wiimote) or expansion structure. |
| `button` | The button you are interested in. |

**Returns** 1 if the button is released, 0 if not.

### IS_JUST_PRESSED

```c
#define IS_JUST_PRESSED(dev, button) (IS_PRESSED(dev, button) && !IS_HELD(dev, button))
```

Check if a button has just been pressed this event.

| Parameter | Meaning |
| --- | --- |
| `dev` | Pointer to a [`wiimote_t`](#wiimote) or expansion structure. |
| `button` | The button you are interested in. |

**Returns** 1 if the button is pressed, 0 if not.

### WIIUSE_GET_IR_SENSITIVITY

```c
#define WIIUSE_GET_IR_SENSITIVITY(dev, lvl)
```

Return the IR sensitivity level.

| Parameter | Meaning |
| --- | --- |
| `wm` | Pointer to a [`wiimote_t`](#wiimote) structure. |
| `lvl` | \[out\] Pointer to an int that will hold the level setting. If no level is set 'lvl' will be set to 0. |

### WIIUSE_USING_ACC

```c
#define WIIUSE_USING_ACC(wm) ((wm->state & 0x00100) == 0x00100)
```

### WIIUSE_USING_EXP

```c
#define WIIUSE_USING_EXP(wm) ((wm->state & 0x00200) == 0x00200)
```

### WIIUSE_USING_IR

```c
#define WIIUSE_USING_IR(wm) ((wm->state & 0x00400) == 0x00400)
```

### WIIUSE_USING_SPEAKER

```c
#define WIIUSE_USING_SPEAKER(wm) ((wm->state & 0x00800) == 0x00800)
```

### WIIUSE_IS_LED_SET

```c
#define WIIUSE_IS_LED_SET(wm, num) ((wm->leds & WIIMOTE_LED_##num) == WIIMOTE_LED_##num)
```

## Structures

### data_req_t

```c
struct data_req_t {
    lwp_node node;
    ubyte data[48];
    unsigned int len;
    data_req_s state;
    wiiuse_data_cb cb;
    struct data_req_t *next;
};
```

Data read request structure.

| Field | Meaning |
| --- | --- |
| `data` | buffer where read data is written |
| `state` | set to 1 if not using callback and needs to be cleaned up |
| `cb` | read data callback |

### cmd_blk_t

```c
struct cmd_blk_t {
    lwp_node node;
    ubyte data[48];
    uint len;
    cmd_blk_s state;
    cmd_blk_cb cb;
    struct cmd_blk_t *next;
};
```

### vec2b_t

```c
typedef struct vec2b_t {
    ubyte x, y;
} vec2b_t;
```

Unsigned x,y byte vector.

### vec3b_t

```c
typedef struct vec3b_t {
    ubyte x, y, z;
} vec3b_t;
```

Unsigned x,y,z byte vector.

### vec3w_t

```c
typedef struct vec3w_t {
    uword x, y, z;
} vec3w_t;
```

### vec3f_t

```c
typedef struct vec3f_t {
    float x, y, z;
} vec3f_t;
```

Signed x,y,z float struct.

### orient_t

```c
typedef struct orient_t {
    float roll;
    float pitch;
    float yaw;
    float a_roll;
    float a_pitch;
} orient_t;
```

Orientation struct.

Yaw, pitch, and roll range from -180 to 180 degrees.

| Field | Meaning |
| --- | --- |
| `roll` | roll, this may be smoothed if enabled |
| `pitch` | pitch, this may be smoothed if enabled |
| `a_roll` | absolute roll, unsmoothed |
| `a_pitch` | absolute pitch, unsmoothed |

### gforce_t

```c
typedef struct gforce_t {
    float x, y, z;
} gforce_t;
```

Gravity force struct.

### accel_t

```c
typedef struct accel_t {
    struct vec3w_t cal_zero;
    struct vec3w_t cal_g;
    float st_roll;
    float st_pitch;
    float st_alpha;
} accel_t;
```

Accelerometer struct. For any device with an accelerometer.

| Field | Meaning |
| --- | --- |
| `cal_zero` | zero calibration |
| `cal_g` | 1g difference around 0cal |
| `st_roll` | last smoothed roll value |
| `st_pitch` | last smoothed roll pitch |
| `st_alpha` | alpha value for smoothing \[0-1\] |

### ir_dot_t

```c
typedef struct ir_dot_t {
    ubyte visible;
    short rx;
    short ry;
    ubyte size;
} ir_dot_t;
```

A single IR source.

| Field | Meaning |
| --- | --- |
| `visible` | if the IR source is visible |
| `rx` | raw X coordinate (0-1023) |
| `ry` | raw Y coordinate (0-767) |
| `size` | size of the IR dot (0-15) |

### fdot_t

```c
typedef struct fdot_t {
    float x,y;
} fdot_t;
```

### sb_t

```c
typedef struct sb_t {
    fdot_t dots[2];
    fdot_t acc_dots[2];
    fdot_t rot_dots[2];
    float angle;
    float off_angle;
    float score;
} sb_t;
```

### ir_t

```c
typedef struct ir_t {
    struct ir_dot_t dot[4];
    ubyte num_dots;
    int state;
    int raw_valid;
    sb_t sensorbar;
    float ax;
    float ay;
    float distance;
    float z;
    float angle;
    int smooth_valid;
    float sx;
    float sy;
    float error_cnt;
    float glitch_cnt;
    int valid;
    float x;
    float y;
    enum aspect_t aspect;
    enum ir_position_t pos;
    unsigned int vres[2];
    int offset[2];
} ir_t;
```

IR struct. Hold all data related to the IR tracking.

| Field | Meaning |
| --- | --- |
| `dot` | IR dots |
| `num_dots` | number of dots at this time |
| `state` | keeps track of the IR state |
| `raw_valid` | is the raw position valid? |
| `sensorbar` | sensor bar, detected or guessed |
| `ax` | raw X coordinate |
| `ay` | raw Y coordinate |
| `distance` | pixel width of the sensor bar |
| `z` | calculated distance in meters |
| `angle` | angle of the wiimote to the sensor bar |
| `smooth_valid` | is the smoothed position valid? |
| `sx` | smoothed X coordinate |
| `sy` | smoothed Y coordinate |
| `error_cnt` | error count, for smoothing algorithm |
| `glitch_cnt` | glitch count, same |
| `valid` | is the bounded position valid? |
| `x` | bounded X coordinate |
| `y` | bounded Y coordinate |
| `aspect` | aspect ratio of the screen |
| `pos` | IR sensor bar position |
| `vres` | IR virtual screen resolution |
| `offset` | IR XY correction offset |

### joystick_t

```c
typedef struct joystick_t {
    struct vec2b_t max;
    struct vec2b_t min;
    struct vec2b_t center;
    struct vec2b_t pos;
    float ang;
    float mag;
} joystick_t;
```

Joystick calibration structure.

The angle *ang* is relative to the positive y-axis into quadrant I and ranges from 0 to 360 degrees. So if the joystick is held straight upwards then angle is 0 degrees. If it is held to the right it is 90, down is 180, and left is 270.

The magnitude *mag* is the distance from the center to where the joystick is being held. The magnitude ranges from 0 to 1. If the joystick is only slightly tilted from the center the magnitude will be low, but if it is closer to the outter edge the value will be higher.

| Field | Meaning |
| --- | --- |
| `max` | maximum joystick values |
| `min` | minimum joystick values |
| `center` | center joystick values |
| `pos` | raw position values |
| `ang` | angle the joystick is being held |
| `mag` | magnitude of the joystick (range 0-1) |

### nunchuk_t

```c
typedef struct nunchuk_t {
    struct accel_t accel_calib;
    struct joystick_t js;
    int* flags;
    ubyte btns;
    ubyte btns_last;
    ubyte btns_held;
    ubyte btns_released;
    struct vec3w_t accel;
    struct orient_t orient;
    struct gforce_t gforce;
} nunchuk_t;
```

Nunchuk expansion device.

| Field | Meaning |
| --- | --- |
| `accel_calib` | nunchuk accelerometer calibration |
| `js` | joystick calibration |
| `flags` | options flag (points to `wiimote_t.flags`) |
| `btns` | what buttons have just been pressed |
| `btns_last` | what buttons have just been pressed |
| `btns_held` | what buttons are being held down |
| `btns_released` | what buttons were just released this |
| `accel` | current raw acceleration data |
| `orient` | current orientation on each axis |
| `gforce` | current gravity forces on each axis |

### classic_ctrl_t

**Changed from libogc**

```c
typedef struct classic_ctrl_t {
    uword btns;
    uword btns_last;
    uword btns_held;
    uword btns_released;
    ubyte rs_raw;
    ubyte ls_raw;
    float r_shoulder;
    float l_shoulder;
    struct joystick_t ljs;
    struct joystick_t rjs;
   ubyte type;
} classic_ctrl_t;
```

In libogc:

```c
typedef struct classic_ctrl_t {
    u32 btns;
    u32 btns_last;
    u32 btns_held;
    u32 btns_released;
    ubyte rs_raw;
    ubyte ls_raw;
    float r_shoulder;
    float l_shoulder;
    struct joystick_t ljs;
    struct joystick_t rjs;
    ubyte type;
    ubyte charging;
    ubyte wired;
    ubyte battery;
} classic_ctrl_t;
```

Classic controller expansion device.

| Field | Meaning |
| --- | --- |
| `btns` | what buttons have just been pressed |
| `btns_last` | what buttons have just been pressed |
| `btns_held` | what buttons are being held down |
| `btns_released` | what buttons were just released this |
| `r_shoulder` | right shoulder button (range 0-1) |
| `l_shoulder` | left shoulder button (range 0-1) |
| `ljs` | left joystick calibration |
| `rjs` | right joystick calibration |
| `type` | original, pro, wiiu pro |

### guitar_hero_3_t

**Changed from libogc**

```c
typedef struct guitar_hero_3_t {
    uword btns;
    uword btns_last;
    uword btns_held;
    uword btns_released;
    ubyte wb_raw;
    ubyte tb_raw;
    float whammy_bar;
    int touch_bar;
    struct joystick_t js;
} guitar_hero_3_t;
```

In libogc:

```c
typedef struct guitar_hero_3_t {
    short btns;
    short btns_last;
    short btns_held;
    short btns_released;
    ubyte wb_raw;
    float whammy_bar;
    ubyte tb_raw;
    int touch_bar;
    struct joystick_t js;
} guitar_hero_3_t;
```

Guitar Hero 3 expansion device.

| Field | Meaning |
| --- | --- |
| `btns` | what buttons have just been pressed |
| `btns_last` | what buttons have just been pressed |
| `btns_held` | what buttons are being held down |
| `btns_released` | what buttons were just released this |
| `whammy_bar` | whammy bar (range 0-1) |
| `touch_bar` | touch bar |
| `js` | joystick calibration |

### wii_board_t

```c
typedef struct wii_board_t {
    float tl;
    float tr;
    float bl;
    float br;
    short rtl;
    short rtr;
    short rbl;
    short rbr;
    short ctl[3];
    short ctr[3];
    short cbl[3];
    short cbr[3];
    float x;
    float y;
} wii_board_t;
```

Wii Balance Board expansion device.

### motion_plus_t

```c
struct motion_plus_t {
    short rx;
    short ry;
    short rz;
    ubyte status;
    ubyte ext;
};
```

Wii Motion Plus expansion device.

### expansion_t

```c
typedef struct expansion_t {
    int type;
    union {
        struct nunchuk_t nunchuk;
        struct classic_ctrl_t classic;
        struct guitar_hero_3_t gh3;
  struct wii_board_t wb;
        struct motion_plus_t mp;
    };
} expansion_t;
```

Generic expansion device plugged into wiimote.

| Field | Meaning |
| --- | --- |
| `type` | type of expansion attached |

### wiimote_state_t

**Changed from libogc**

```c
typedef struct wiimote_state_t {
    uword btns;
    struct ir_t ir;
    struct vec3w_t accel;
    struct expansion_t exp;
} wiimote_state_t;
```

In libogc:

```c
typedef struct wiimote_state_t {
    unsigned short btns;
    struct ir_t ir;
    struct vec3w_t accel;
    struct expansion_t exp;
} wiimote_state_t;
```

Significant data from the previous event.

### wiimote

**Changed from libogc**

```c
typedef struct wiimote_t {
    WCONST int unid;
    #if defined(_WIN32)
        WCONST HANDLE dev_handle;
        WCONST OVERLAPPED hid_overlap;
        WCONST enum win_bt_stack_t stack;
        WCONST int timeout;
        WCONST ubyte normal_timeout;
        WCONST ubyte exp_timeout;
    #elif defined(GEKKO)
        WCONST lwp_queue cmdq;
        WCONST struct bd_addr bdaddr;
        WCONST char bdaddr_str[18];
        WCONST struct bte_pcb *sock;
        WCONST wii_event_cb event_cb;
    #elif defined(unix)
        WCONST bdaddr_t bdaddr;
        WCONST char bdaddr_str[18];
        WCONST int out_sock;
        WCONST int in_sock;
    #endif
    WCONST int state;
    WCONST ubyte leds;
#ifdef GEKKO
    WCONST ubyte battery_level;
#else
    WCONST float battery_level;
#endif
    WCONST int flags;
    WCONST ubyte handshake_state;
    WCONST ubyte expansion_state;
    WCONST struct data_req_t* data_req;
    WCONST struct cmd_blk_t *cmd_head;
    WCONST struct cmd_blk_t *cmd_tail;
    WCONST struct accel_t accel_calib;
    WCONST struct expansion_t exp;
    WCONST struct vec3w_t accel;
    WCONST struct orient_t orient;
    WCONST struct gforce_t gforce;
    WCONST struct ir_t ir;
    WCONST uword btns;
    WCONST uword btns_last;
    WCONST uword btns_held;
    WCONST uword btns_released;
    WCONST struct wiimote_state_t lstate;
    WCONST WIIUSE_EVENT_TYPE event;
    WCONST ubyte event_buf[MAX_PAYLOAD];
    WCONST ubyte motion_plus_id[6];
} wiimote;
```

In libogc:

```c
typedef struct wiimote_t {
    WCONST int unid;
    #if defined(_WIN32)
        WCONST HANDLE dev_handle;
        WCONST OVERLAPPED hid_overlap;
        WCONST enum win_bt_stack_t stack;
        WCONST int timeout;
        WCONST ubyte normal_timeout;
        WCONST ubyte exp_timeout;
    #elif defined(GEKKO)
        WCONST lwp_queue cmdq;
        WCONST u8 *queue_buffer;
        WCONST struct bd_addr bdaddr;
        WCONST char bdaddr_str[18];
        WCONST struct bte_pcb *sock;
        WCONST wii_event_cb event_cb;
    #elif defined(unix)
        WCONST bdaddr_t bdaddr;
        WCONST char bdaddr_str[18];
        WCONST int out_sock;
        WCONST int in_sock;
    #endif
    WCONST int state;
    WCONST ubyte leds;
#ifdef GEKKO
    WCONST ubyte battery_level;
#else
    WCONST float battery_level;
#endif
    WCONST int flags;
    WCONST ubyte handshake_state;
    WCONST ubyte expansion_state;
    WCONST struct data_req_t* data_req;
    WCONST struct cmd_blk_t *cmd_head;
    WCONST struct cmd_blk_t *cmd_tail;
    WCONST struct accel_t accel_calib;
    WCONST struct expansion_t exp;
    WCONST struct vec3w_t accel;
    WCONST struct orient_t orient;
    WCONST struct gforce_t gforce;
    WCONST struct ir_t ir;
    WCONST unsigned short btns;
    WCONST unsigned short btns_last;
    WCONST unsigned short btns_held;
    WCONST unsigned short btns_released;
    WCONST struct wiimote_state_t lstate;
    WCONST WIIUSE_EVENT_TYPE event;
    WCONST ubyte event_buf[MAX_PAYLOAD];
    WCONST ubyte motion_plus_id[6];
} wiimote;
```

Wiimote structure.

| Field | Meaning |
| --- | --- |
| `unid` | user specified id |
| `bdaddr` | bt address |
| `bdaddr_str` | readable bt address |
| `sock` | output socket |
| `event_cb` | event callback |
| `state` | various state flags |
| `leds` | currently lit leds |
| `battery_level` | battery level |
| `flags` | options flag |
| `handshake_state` | the state of the connection handshake |
| `expansion_state` | the state of the expansion handshake |
| `data_req` | list of data read requests |
| `accel_calib` | wiimote accelerometer calibration |
| `exp` | wiimote expansion device |
| `accel` | current raw acceleration data |
| `orient` | current orientation on each axis |
| `gforce` | current gravity forces on each axis |
| `ir` | IR data |
| `btns` | what buttons are down |
| `btns_last` | what buttons were down before |
| `btns_held` | what buttons are and were held down |
| `btns_released` | what buttons were just released |
| `lstate` | last saved state |
| `event` | type of event that occured |
| `event_buf` | event buffer |

### wiimote_listen

**Changed from libogc**

```c
typedef struct wiimote_listen_t {
    WCONST struct bd_addr bdaddr;
    WCONST struct bte_pcb *sock;
    WCONST struct wiimote_t *(*assign_cb)(struct bd_addr *bdaddr);
    WCONST struct wiimote_t *wm;
} wiimote_listen;
```

In libogc:

```c
typedef struct wiimote_listen_t {
    WCONST u8 name[0x40];
    WCONST struct bd_addr bdaddr;
    WCONST struct bte_pcb *sock;
    WCONST struct wiimote_t *(*assign_cb)(struct wiimote_listen_t *wml, u8 err);
    WCONST struct wiimote_t *wm;
} wiimote_listen;
```

Wiimote listen structure.

## Types

### ir_position_t

```c
enum ir_position_t {
    WIIUSE_IR_ABOVE,
    WIIUSE_IR_BELOW,
};
```

### ir_position_t

```c
typedef enum ir_position_t ir_position_t;
```

### ubyte

```c
typedef unsigned char ubyte;
```

### sbyte

```c
typedef char sbyte;
```

### uword

```c
typedef unsigned short uword;
```

### sword

```c
typedef short sword;
```

### uint

```c
typedef unsigned int uint;
```

### sint

```c
typedef char sint;
```

### wii_event_cb

```c
typedef void(* wii_event_cb) (struct wiimote_t *, s32 event);
```

### wiiuse_data_cb

```c
typedef void(* wiiuse_data_cb) (struct wiimote_t *wm, ubyte *data, unsigned short len);
```

Callback that handles a read event.

See also: [`wiiuse_init()`](#wiiuse_init)

A registered function of this type is called automatically by the wiiuse library when the wiimote has returned the full data requested by a previous call to [`wiiuse_read_data()`](#wiiuse_read_data).

### data_req_s

```c
enum data_req_s {
    REQ_READY = 0,
    REQ_SENT,
    REQ_DONE,
};
```

### data_req_s

```c
typedef enum data_req_s data_req_s;
```

### cmd_blk_cb

```c
typedef void(* cmd_blk_cb) (struct wiimote_t *wm, ubyte *data, uword len);
```

### cmd_blk_s

**Changed from libogc**

```c
enum cmd_blk_s {
    CMD_READY = 0,
    CMD_SENT,
    CMD_DONE,
};
```

In libogc:

```c
enum cmd_blk_s {
    CMD_READY = 0,
    CMD_SENT,
    CMD_DONE,
    CMD_FAILED,
};
```

### cmd_blk_s

```c
typedef enum cmd_blk_s cmd_blk_s;
```

### aspect_t

```c
enum aspect_t {
    WIIUSE_ASPECT_4_3,
    WIIUSE_ASPECT_16_9,
};
```

Screen aspect ratio.

### aspect_t

```c
typedef enum aspect_t aspect_t;
```

### win_bt_stack_t

```c
enum win_bt_stack_t {
    WIIUSE_STACK_UNKNOWN,
    WIIUSE_STACK_MS,
    WIIUSE_STACK_BLUESOLEIL,
};
```

### win_bt_stack_t

```c
typedef enum win_bt_stack_t win_bt_stack_t;
```

### WIIUSE_EVENT_TYPE

```c
enum WIIUSE_EVENT_TYPE {
    WIIUSE_NONE = 0,
    WIIUSE_EVENT,
    WIIUSE_STATUS,
    WIIUSE_CONNECT,
    WIIUSE_DISCONNECT,
    WIIUSE_UNEXPECTED_DISCONNECT,
    WIIUSE_READ_DATA,
    WIIUSE_ACK,
    WIIUSE_NUNCHUK_INSERTED,
    WIIUSE_NUNCHUK_REMOVED,
    WIIUSE_CLASSIC_CTRL_INSERTED,
    WIIUSE_CLASSIC_CTRL_REMOVED,
    WIIUSE_GUITAR_HERO_3_CTRL_INSERTED,
    WIIUSE_GUITAR_HERO_3_CTRL_REMOVED,
    WIIUSE_WII_BOARD_INSERTED,
    WIIUSE_WII_BOARD_REMOVED,
    WIIUSE_MOTION_PLUS_ACTIVATED,
    WIIUSE_MOTION_PLUS_REMOVED,
};
```

Events that wiiuse can generate from a poll.

### WIIUSE_EVENT_TYPE

```c
typedef enum WIIUSE_EVENT_TYPE WIIUSE_EVENT_TYPE;
```

## Constants

### Other constants

| Name | Value | Compared |
| --- | --- | --- |
| `WCONST` | `const` |  |
| `WIIMOTE_LED_NONE` | `0x00` |  |
| `WIIMOTE_LED_1` | `0x10` |  |
| `WIIMOTE_LED_2` | `0x20` |  |
| `WIIMOTE_LED_3` | `0x40` |  |
| `WIIMOTE_LED_4` | `0x80` |  |
| `WIIMOTE_BUTTON_LEFT` | `0x0001` | Was `0x0100` |
| `WIIMOTE_BUTTON_RIGHT` | `0x0002` | Was `0x0200` |
| `WIIMOTE_BUTTON_DOWN` | `0x0004` | Was `0x0400` |
| `WIIMOTE_BUTTON_UP` | `0x0008` | Was `0x0800` |
| `WIIMOTE_BUTTON_PLUS` | `0x0010` | Was `0x1000` |
| `WIIMOTE_BUTTON_ZACCEL_BIT4` | `0x0020` | Was `0x2000` |
| `WIIMOTE_BUTTON_ZACCEL_BIT5` | `0x0040` | Was `0x4000` |
| `WIIMOTE_BUTTON_UNKNOWN` | `0x0080` | Was `0x8000` |
| `WIIMOTE_BUTTON_TWO` | `0x0100` | Was `0x0001` |
| `WIIMOTE_BUTTON_ONE` | `0x0200` | Was `0x0002` |
| `WIIMOTE_BUTTON_B` | `0x0400` | Was `0x0004` |
| `WIIMOTE_BUTTON_A` | `0x0800` | Was `0x0008` |
| `WIIMOTE_BUTTON_MINUS` | `0x1000` | Was `0x0010` |
| `WIIMOTE_BUTTON_ZACCEL_BIT6` | `0x2000` | Was `0x0020` |
| `WIIMOTE_BUTTON_ZACCEL_BIT7` | `0x4000` | Was `0x0040` |
| `WIIMOTE_BUTTON_HOME` | `0x8000` | Was `0x0080` |
| `WIIMOTE_BUTTON_ALL` | `0x9F1F` | Was `0x1F9F` |
| `NUNCHUK_BUTTON_Z` | `0x01` |  |
| `NUNCHUK_BUTTON_C` | `0x02` |  |
| `NUNCHUK_BUTTON_ALL` | `0x03` |  |
| `CLASSIC_CTRL_BUTTON_FULL_R` | `0x0002` | Was `0x0200` |
| `CLASSIC_CTRL_BUTTON_PLUS` | `0x0004` | Was `0x0400` |
| `CLASSIC_CTRL_BUTTON_HOME` | `0x0008` | Was `0x0800` |
| `CLASSIC_CTRL_BUTTON_MINUS` | `0x0010` | Was `0x1000` |
| `CLASSIC_CTRL_BUTTON_FULL_L` | `0x0020` | Was `0x2000` |
| `CLASSIC_CTRL_BUTTON_DOWN` | `0x0040` | Was `0x4000` |
| `CLASSIC_CTRL_BUTTON_RIGHT` | `0x0080` | Was `0x8000` |
| `CLASSIC_CTRL_BUTTON_UP` | `0x0100` | Was `0x0001` |
| `CLASSIC_CTRL_BUTTON_LEFT` | `0x0200` | Was `0x0002` |
| `CLASSIC_CTRL_BUTTON_ZR` | `0x0400` | Was `0x0004` |
| `CLASSIC_CTRL_BUTTON_X` | `0x0800` | Was `0x0008` |
| `CLASSIC_CTRL_BUTTON_A` | `0x1000` | Was `0x0010` |
| `CLASSIC_CTRL_BUTTON_Y` | `0x2000` | Was `0x0020` |
| `CLASSIC_CTRL_BUTTON_B` | `0x4000` | Was `0x0040` |
| `CLASSIC_CTRL_BUTTON_ZL` | `0x8000` | Was `0x0080` |
| `CLASSIC_CTRL_BUTTON_ALL` | `0xFFFE` | Was `0xFEFF` |
| `GUITAR_HERO_3_BUTTON_PLUS` | `0x0004` | Was `0x0400` |
| `GUITAR_HERO_3_BUTTON_MINUS` | `0x0010` | Was `0x1000` |
| `GUITAR_HERO_3_BUTTON_STRUM_DOWN` | `0x0040` | Was `0x4000` |
| `GUITAR_HERO_3_BUTTON_STRUM_UP` | `0x0100` | Was `0x0001` |
| `GUITAR_HERO_3_BUTTON_YELLOW` | `0x0800` | Was `0x0008` |
| `GUITAR_HERO_3_BUTTON_GREEN` | `0x1000` | Was `0x0010` |
| `GUITAR_HERO_3_BUTTON_BLUE` | `0x2000` | Was `0x0020` |
| `GUITAR_HERO_3_BUTTON_RED` | `0x4000` | Was `0x0040` |
| `GUITAR_HERO_3_BUTTON_ORANGE` | `0x8000` | Was `0x0080` |
| `GUITAR_HERO_3_BUTTON_ALL` | `0xFFFE` | Was `0xFEFF` |
| `GUITAR_HERO_3_TOUCH_AVAILABLE` | `0x1000` |  |
| `GUITAR_HERO_3_TOUCH_GREEN` | `0x1001` |  |
| `GUITAR_HERO_3_TOUCH_RED` | `0x1002` |  |
| `GUITAR_HERO_3_TOUCH_YELLOW` | `0x1004` |  |
| `GUITAR_HERO_3_TOUCH_BLUE` | `0x1008` |  |
| `GUITAR_HERO_3_TOUCH_ORANGE` | `0x1010` |  |
| `WIIUSE_SMOOTHING` | `0x01` |  |
| `WIIUSE_CONTINUOUS` | `0x02` |  |
| `WIIUSE_ACCEL_THRESH` | `0x04` |  |
| `WIIUSE_IR_THRESH` | `0x08` |  |
| `WIIUSE_JS_THRESH` | `0x10` |  |
| `WIIUSE_INIT_FLAGS` | `WIIUSE_SMOOTHING` |  |
| `WIIUSE_ORIENT_PRECISION` | `100.0f` |  |
| `EXP_NONE` | `0` |  |
| `EXP_NUNCHUK` | `1` |  |
| `EXP_CLASSIC` | `2` |  |
| `EXP_GUITAR_HERO_3` | `3` |  |
| `EXP_WII_BOARD` | `4` |  |
| `EXP_MOTION_PLUS` | `5` |  |
| `MAX_PAYLOAD` | `32` |  |
| `WIIUSE_EXPORT` | `WIIUSE_IMPORT_DECL` |  |

## Not in libogc2

These are in libogc's `wiiuse/wiiuse.h`, but not in libogc2.

- `WII_U_PRO_CTRL_BUTTON_RSTICK`
- `WII_U_PRO_CTRL_BUTTON_LSTICK`
- `WII_U_PRO_CTRL_BUTTON_EXTRA`
- `WII_U_PRO_CTRL_BUTTON_ALL`
- `WII_U_PRO_CTRL_CHARGING`
- `WII_U_PRO_CTRL_WIRED`
- `WII_U_PRO_CTRL_BATTERY`
- `CLASSIC_TYPE_ORIG`
- `CLASSIC_TYPE_PRO`
- `CLASSIC_TYPE_WIIU`
- `wiiuse_accept()`
