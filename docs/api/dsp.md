<!-- Made by tools/generate.mjs from https://github.com/extremscorner/libogc2/blob/HEAD/include/ogc/dsp.h . Do not edit: change the headers, or written/. -->

# ogc/dsp.h

`#include <ogc/dsp.h>`

DSP subsystem.

**Compared with libogc:** 1 new.

## Functions

### DSP_Init

```c
void DSP_Init(void);
```

Initialize DSP subsystem.

### DSP_CheckInit

**New in libogc2**

```c
BOOL DSP_CheckInit(void);
```

Get the DSP subsystem initialization flag.

**Returns** TRUE if the DSP subsystem has been initialized(via DSP_Init()) FALSE if the DSP subsystem has not been initialized, or has been reset(via DSP_Reset())

### DSP_CheckMailTo

```c
u32 DSP_CheckMailTo(void);
```

Check if mail was sent to DSP.

**Returns** 1: mail sent, 0: mail on route

### DSP_CheckMailFrom

```c
u32 DSP_CheckMailFrom(void);
```

Check for mail from DSP.

**Returns** 1: has mail, 0: no mail

### DSP_ReadMailFrom

```c
u32 DSP_ReadMailFrom(void);
```

Read mail from DSP.

**Returns** mail value received

### DSP_AssertInt

```c
void DSP_AssertInt(void);
```

Asserts the processor interface interrupt.

### DSP_SendMailTo

```c
void DSP_SendMailTo(u32 mail);
```

Send mail to DSP.

| Parameter | Meaning |
| --- | --- |
| `mail` | value to send |

### DSP_ReadCPUtoDSP

```c
u32 DSP_ReadCPUtoDSP(void);
```

Read back CPU-\>DSP mailbox.

**Returns** mail value received

### DSP_AddTask

```c
dsptask_t *DSP_AddTask(dsptask_t *task);
```

Add a DSP task to the tasklist and start executing if necessary.

| Parameter | Meaning |
| --- | --- |
| `task` | pointer to a [`dsptask_t`](#dsptask_t) structure which holds all necessary values for DSP task execution. |

**Returns** current task

### DSP_AssertTask

```c
dsptask_t *DSP_AssertTask(dsptask_t *task);
```

### DSP_CancelTask

```c
void DSP_CancelTask(dsptask_t *task);
```

### DSP_Reset

```c
void DSP_Reset(void);
```

### DSP_Halt

```c
void DSP_Halt(void);
```

### DSP_Unhalt

```c
void DSP_Unhalt(void);
```

### DSP_GetDMAStatus

```c
u32 DSP_GetDMAStatus(void);
```

### DSP_RegisterCallback

```c
DSPCallback DSP_RegisterCallback(DSPCallback usr_cb);
```

Register an user's interrupt callback. This may be used to handle DSP interrupts on its own. By default a system default callback is installed on [`DSP_Init()`](#dsp_init).

| Parameter | Meaning |
| --- | --- |
| `user_cb` | pointer to the user's interrupt callback function. \\ |

**Returns** pointer to old interrupt callback function.

## Structures

### dsptask_t

```c
struct _dsp_task {
    vu32 state;
    vu32 prio;
    vu32 flags;
    void *iram_maddr;
    u32 iram_len;
    u32 iram_addr;
    void *dram_maddr;
    u32 dram_len;
    u32 dram_addr;
    u16 init_vec;
    u16 resume_vec;
    DSPTaskCallback init_cb;
    DSPTaskCallback res_cb;
    DSPTaskCallback done_cb;
    DSPTaskCallback req_cb;
    struct _dsp_task *next;
    struct _dsp_task *prev;
};
typedef struct _dsp_task dsptask_t;
```

forward typdef to struct [`_dsp_task`](#dsptask_t). This struture holds certain DSP task information for execution.

| Field | Meaning |
| --- | --- |
| `state` | current task [state](#dsp-task-states) set |
| `prio` | priority of the task |
| `flags` | currnet task [`flag(s)`](#dsp-task-flags) set. |
| `iram_maddr` | main memory address of i-ram image. NOTE: Has to be aligned on a 32byte boundery! |
| `iram_len` | size of i-ram image. NOTE: Should be a multiple of 32 |
| `iram_addr` | DSP i-ram address to load the image to. |
| `dram_maddr` | main memory address of d-ram image. NOTE: Has to be aligned on a 32byte boundery! |
| `dram_len` | size of d-ram image. NOTE: Should be a multiple of 32 |
| `dram_addr` | DSP d-ram address to load the image to. |
| `init_vec` | initialization vector. depends on the DSP code to execute. |
| `resume_vec` | resume vector. depends on the DSP code to execute. |
| `init_cb` | pointer to the user's init callback function. Called durring task initialization. |
| `res_cb` | pointer to the user's resume callback function. Called when the task should resume. |
| `done_cb` | pointer to the user's done callback function. Called when the task has finished. |
| `req_cb` | pointer to the user's request callback function. Used to retrieve data from main application durring execution. |
| `next` | pointer to the next task in the doubly linked list. |
| `prev` | pointer to the previous task in the doubly linked list. |

## Types

### DSPTaskCallback

```c
typedef void(* DSPTaskCallback) (dsptask_t *task);
```

function pointer typedef for the user's DSP task callbacks

### DSPCallback

```c
typedef void(* DSPCallback) (void);
```

function pointer typedef for the user's DSP interrupt callback

## Constants

### DSP task states

DSP task state indicating DSP task's current operation.

| Name | Value | Meaning |
| --- | --- | --- |
| `DSPTASK_INIT` | `0` | DSP task is initializing |
| `DSPTASK_RUN` | `1` | DSP task is running |
| `DSPTASK_YIELD` | `2` | DSP task has yield |
| `DSPTASK_DONE` | `3` | DSP task is done/ready |

### DSP task flags

DSP task queue state flag indicating the task's current queue state. Multiple states are OR'd.

| Name | Value | Meaning |
| --- | --- | --- |
| `DSPTASK_CLEARALL` | `0x00000000` | DSP task emtpy/ready |
| `DSPTASK_ATTACH` | `0x00000001` | DSP task attached |
| `DSPTASK_CANCEL` | `0x00000002` | DSP task canceled |
