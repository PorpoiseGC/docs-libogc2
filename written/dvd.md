Work for the drive goes through a queue. You give each command a `dvdcmdblk`, which must stay in memory until the command is done.

- **Two forms.** The plain form puts your thread to sleep until the drive is done. The `Async` form returns at once, and calls your function later from an interrupt.
- **Priority.** `Prio` functions take a priority from 0 to 3. Commands with a lower number go first. The forms without `Prio` use 2.
- **Results.** A callback gets the number of bytes moved, or `DVD_ERROR_OK` when there is nothing to count. A negative number is one of the `DVD_ERROR_*` values.
- **Buffers.** The drive writes straight to memory, so align a buffer to 32 bytes and make its length a multiple of 32. The library looks after the data cache, unless you turn that off with `DVD_SetAutoInvalidation`.

Descriptions on this page that are not in the header were written for these docs, from the library's source.

### DVD_Pause

Stops the queue. A command that has started still finishes, and new ones wait until `DVD_Resume`.

### DVD_Resume

Starts the queue again after `DVD_Pause`.

### DVD_ResetRequired

Tells you if the drive needs a `DVD_Reset` before it can be used again.

**Returns** 1 if it does, or else 0.

### DVD_CheckDisk

Tells you if the drive looks ready, without sending it a command.

**Returns** 1 if it does. 0 if the cover is or was open, the disc is missing or wrong, the motor is stopped, or there was a fatal error.

### DVD_GetDriveStatus

Tells you what the drive is doing.

**Returns** one of the `DVD_STATE_*` values. `DVD_STATE_END` means that it has nothing to do, and `DVD_STATE_PAUSING` that `DVD_Pause` stopped the queue.

### DVD_GetCmdBlockStatus

Tells you how far a command is. `DVD_STATE_COVER_CLOSED` is reported as `DVD_STATE_BUSY`.

**Returns** one of the `DVD_STATE_*` values.

### DVD_ReadImmPrio

Sends the drive a command of your own and reads a short answer through a register, not memory. `cmdbuf` holds the three words for the drive's command registers. `len` is at most 4 bytes. Waits until the drive is done.

**Returns** `len`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadImmAsyncPrio

Does what `DVD_ReadImmPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_WriteImmPrio

Sends the drive a command of your own, with up to 4 bytes of data through a register. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** `len`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_WriteImmAsyncPrio

Does what `DVD_WriteImmPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadDmaPrio

Sends the drive a command of your own and reads the answer into memory. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadDmaAsyncPrio

Does what `DVD_ReadDmaPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_WriteDmaPrio

Sends the drive a command of your own, with data from memory. `cmdbuf` holds the three words for the drive's command registers. Waits until the drive is done.

**Returns** the number of bytes written, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_WriteDmaAsyncPrio

Does what `DVD_WriteDmaPrio` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GcodeRead

Reads from the SD card of a GC Loader. `len` is in bytes, but `offset` is in blocks of 512 bytes. Waits until the drive is done.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GcodeReadAsync

Does what `DVD_GcodeRead` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GcodeWrite

Writes to the SD card of a GC Loader. Both `len` and `offset` are in blocks of 512 bytes. Waits until the drive is done.

**Returns** the number of blocks written, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GcodeWriteAsync

Does what `DVD_GcodeWrite` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_SpinUpDrive

Resets the drive's registers and starts the motor. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_SpinUpDriveAsync

Does what `DVD_SpinUpDrive` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_Inquiry

Asks the drive for its version and release date, and puts them in `info`. Waits until the drive is done.

**Returns** the size of the answer, 32 bytes, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_InquiryAsync

Does what `DVD_Inquiry` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_StopMotor

Stops the motor. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_StopMotorAsync

Does what `DVD_StopMotor` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadAbsPrio

Reads `len` bytes, starting `offset` bytes from the start of the disc. Waits until the drive is done.

It refuses an `offset` below 0, or at 8,511,160,320 or above.

**Returns** the number of bytes read, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_ReadAbsAsyncPrio

Does what `DVD_ReadAbsPrio` does, but returns at once and calls `cb` when it is done. It does not check `offset`.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadAbsAsyncForBS

Reads like `DVD_ReadAbsAsync`, with its own command number inside the library. It is meant for programs that start a disc.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_SeekAbsPrio

Moves the drive's head to `offset` bytes from the start of the disc, so that a later read there starts sooner. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_SeekAbsAsyncPrio

Does what `DVD_SeekAbsPrio` does, but returns at once and calls `cb` when it is done. It does not check `offset`.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_CancelAsync

Cancels a command. A waiting command leaves the queue, and a read that has started is broken off. The command's own callback gets `DVD_ERROR_CANCELED`, then `cb` gets `DVD_ERROR_OK`. `cb` may be `NULL`.

**Returns** 1, or 0 if it could not cancel, for example because another cancel is not done yet.

### DVD_CancelAllAsync

Cancels every command in the queue, and the one that has started. `cb` is called once, at the end.

**Returns** 1, or 0 if it could not cancel the command that has started.

### DVD_PrepareStreamAbs

Starts streamed audio from the disc. Both `len` and `offset` are in bytes, and must be multiples of 32,768. Waits until the drive is done.

Do not use it while a stream that was told to stop at its end is still playing. The drive then ignores the request, and this function keeps waiting. Use `DVD_PrepareStreamAbsAsync`.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_PrepareStreamAbsAsync

Does what `DVD_PrepareStreamAbs` does, but returns at once and calls `cb` when it is done. `cb` gets `DVD_ERROR_IGNORED` if a stream that was told to stop at its end is still playing.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_CancelStream

Stops streamed audio at once. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_CancelStreamAsync

Does what `DVD_CancelStream` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_StopStreamAtEnd

Lets streamed audio play to its end, then stops it. Waits until the drive is done.

**Returns** `DVD_ERROR_OK`, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_StopStreamAtEndAsync

Does what `DVD_StopStreamAtEnd` does, but returns at once and calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamErrorStatus

Asks the drive for the state of streamed audio. Waits until the drive is done.

**Returns** the drive's answer, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamErrorStatusAsync

Does what `DVD_GetStreamErrorStatus` does, but returns at once and calls `cb` when it is done. `cb` gets the answer as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamPlayAddr

Asks the drive where on the disc streamed audio is playing. Waits until the drive is done.

**Returns** the place, in bytes from the start of the disc, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamPlayAddrAsync

Does what `DVD_GetStreamPlayAddr` does, but returns at once and calls `cb` when it is done. `cb` gets the place as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamStartAddr

Asks the drive where on the disc the current stream starts. Waits until the drive is done.

**Returns** the place, in bytes from the start of the disc, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamStartAddrAsync

Does what `DVD_GetStreamStartAddr` does, but returns at once and calls `cb` when it is done. `cb` gets the place as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_GetStreamLength

Asks the drive how long the current stream is. Waits until the drive is done.

**Returns** the drive's answer, `DVD_ERROR_FATAL` or `DVD_ERROR_CANCELED`.

### DVD_GetStreamLengthAsync

Does what `DVD_GetStreamLength` does, but returns at once and calls `cb` when it is done. `cb` gets the answer as its result.

**Returns** 1 when the command is in the queue, or 0 when it is refused.

### DVD_ReadDiskID

Reads the first 32 bytes of the disc, which say which game it is, into `id`. Calls `cb` when it is done.

**Returns** 1 when the command is in the queue, or 0 if `block` or `id` is `NULL`.

### DVD_SetAutoInvalidation

Says if the library looks after the data cache for buffers that you give it. It does so unless you turn it off with 0. Then call `DCInvalidateRange` before a read, and `DCStoreRange` before a write, yourself.

**Returns** the old setting.

### DVD_GetCurrentDiskID

Gives the ID of the disc that `DVD_Mount` found.

**Returns** a pointer to it. It is not `NULL` when there is no disc.

### DVD_ReadImm

Calls `DVD_ReadImmPrio` with priority 2.

### DVD_ReadImmAsync

Calls `DVD_ReadImmAsyncPrio` with priority 2.

### DVD_WriteImm

Calls `DVD_WriteImmPrio` with priority 2.

### DVD_WriteImmAsync

Calls `DVD_WriteImmAsyncPrio` with priority 2.

### DVD_ReadDma

Calls `DVD_ReadDmaPrio` with priority 2.

### DVD_ReadDmaAsync

Calls `DVD_ReadDmaAsyncPrio` with priority 2.

### DVD_WriteDma

Calls `DVD_WriteDmaPrio` with priority 2.

### DVD_WriteDmaAsync

Calls `DVD_WriteDmaAsyncPrio` with priority 2.

### DVD_ReadAbs

Calls `DVD_ReadAbsPrio` with priority 2.

### DVD_ReadAbsAsync

Calls `DVD_ReadAbsAsyncPrio` with priority 2.

### DVD_SeekAbs

Calls `DVD_SeekAbsPrio` with priority 2.

### DVD_SeekAbsAsync

Calls `DVD_SeekAbsAsyncPrio` with priority 2.

### DVD_SetUserData

Keeps a pointer of your own in the command block, to use in the callback.
