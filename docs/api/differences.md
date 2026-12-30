<!-- Made by tools/generate.mjs. Do not edit: change the headers, or written/. -->

# Differences from libogc

Made by comparing the headers of libogc2 r2527.dfcb7e4 with libogc v3.2.1. It shows what a compiler sees: names, types and values. It cannot show a function that kept its signature and now behaves differently.

## Headers only in libogc2

- [`machine/malloc.h`](machine-malloc.md)
- [`machine/string.h`](machine-string.md)
- [`malloc.h`](malloc.md)
- [`ogc/context.h`](context.md)
- [`ogc/dvdlow.h`](dvdlow.md)
- [`ogc/lwp_config.h`](lwp_config.md)
- [`ogc/lwp_messages.h`](lwp_messages.md)
- [`ogc/lwp_mutex.h`](lwp_mutex.md)
- [`ogc/lwp_objmgr.h`](lwp_objmgr.md)
- [`ogc/lwp_priority.h`](lwp_priority.md)
- [`ogc/lwp_sema.h`](lwp_sema.md)
- [`ogc/lwp_stack.h`](lwp_stack.md)
- [`ogc/lwp_states.h`](lwp_states.md)
- [`ogc/lwp_threadq.h`](lwp_threadq.md)
- [`ogc/lwp_threads.h`](lwp_threads.md)
- [`ogc/lwp_tqdata.h`](lwp_tqdata.md)
- [`ogc/mic.h`](mic.md)
- [`ogc/mmce.h`](mmce.md)
- [`ogc/n64.h`](n64.md)
- [`ogc/si_steering.h`](si_steering.md)
- [`ogc/sys_state.h`](sys_state.md)
- [`ogc/timesupp.h`](timesupp.md)
- [`sys/string.h`](sys-string.md)

## Headers only in libogc

- `gcbool.h`
- `mad.h`
- `ogc/aes.h`
- `ogc/console.h`
- `ogc/if_config.h`
- `ogc/sha.h`
- `ogc/wd.h`
- `samplerate.h`
- `tuxedo/env.h`
- `tuxedo/interrupt.h`
- `tuxedo/mailbox.h`
- `tuxedo/mm.h`
- `tuxedo/mm_env.h`
- `tuxedo/ppc/bit.h`
- `tuxedo/ppc/cache.h`
- `tuxedo/ppc/clock.h`
- `tuxedo/ppc/context.h`
- `tuxedo/ppc/exception.h`
- `tuxedo/ppc/intrinsics.h`
- `tuxedo/ppc/spr.h`
- `tuxedo/sync.h`
- `tuxedo/thread.h`
- `tuxedo/tick.h`
- `tuxedo/types.h`

## aesndlib.h

**New:** [`AESND_GetVoiceUserData()`](aesndlib.md#aesnd_getvoiceuserdata), [`AESND_SetVoiceUserData()`](aesndlib.md#aesnd_setvoiceuserdata), [`AESND_SetVoiceFrequencyRatio()`](aesndlib.md#aesnd_setvoicefrequencyratio)

**Changed:** [`AESND_SetVoiceFrequency()`](aesndlib.md#aesnd_setvoicefrequency), [`AESND_PlayVoice()`](aesndlib.md#aesnd_playvoice)

**Not in libogc2:** `AESNDVoiceCallbackArg`, `AESNDAudioCallbackArg`, `AESND_RegisterAudioCallbackWithArg()`, `AESND_AllocateVoiceWithArg()`, `AESND_RegisterVoiceCallbackWithArg()`

## asndlib.h

**Changed:** [`MID_VOLUME`](asndlib.md#voice-volume), [`MAX_VOLUME`](asndlib.md#voice-volume)

**Not in libogc2:** `MAX_SND_VOICES`

## bte/bd_addr.h

**Changed:** [`bd_addr`](bte-bd_addr.md#bd_addr)

**Not in libogc2:** `BD_ADDR_FROM_BYTES()`, `BYTES_FROM_BD_ADDR()`

## bte/bte.h

**New:** [`bte_registerdeviceasync()`](bte-bte.md#bte_registerdeviceasync), [`bte_inquiry()`](bte-bte.md#bte_inquiry), [`bte_inquiry_ex()`](bte-bte.md#bte_inquiry_ex)

**Changed:** [`linkkey_info`](bte-bte.md#linkkey_info), [`bte_pcb`](bte-bte.md#bte_pcb)

**Not in libogc2:** `BD_LINK_KEY_LEN`, `BD_NAME_LEN`, `BD_MAX_INQUIRY_DEVS`, `pair_mode`, `bte_inquiry_res`, `pad_name_info`, `BTE_Close()`, `BTE_SetEvtFilter()`, `BTE_ReadRemoteName()`, `BTE_Inquiry()`, `BTE_PeriodicInquiry()`, `BTE_ExitPeriodicInquiry()`, `BTE_LinkKeyRequestReply()`, `BTE_LinkKeyRequestNegativeReply()`, `BTE_SetHostSyncButtonCallback()`, `BTE_SetConnectionRequestCallback()`, `BTE_SetLinkKeyRequestCallback()`, `BTE_SetLinkKeyNotificationCallback()`, `BTE_GetPairMode()`, `BTE_WriteStoredLinkKey()`, `BTE_ClearStoredLinkKeys()`, `BTE_DeleteStoredLinkKey()`, `bte_free()`, `bte_listenasync()`, `bte_listenasync_step2()`, `bte_connectasync()`, `bte_connectasync_step2()`

## di/di.h

**New:** [`DI_ReadBCA()`](di-di.md#di_readbca)

**Changed:** [`__io_wiidvd`](di-di.md#variables)

**Not in libogc2:** `DI_Read_BCA()`

## gctypes.h

**New:** [`__system_envp`](gctypes.md#variables)

**New constants:** `ENVP_MAGIC`

## iso9660.h

**Changed:** [`ISO9660_Mount()`](iso9660.md#iso9660_mount)

## mp3player.h

**Changed:** [`MP3Player_IsPlaying()`](mp3player.md#mp3player_isplaying)

## network.h

**New:** [`linger`](network.md#linger), [`_IO()`](network.md#_io), [`_IOR()`](network.md#_ior), [`_IOW()`](network.md#_iow), [`_IOWR()`](network.md#_iowr), [`htons()`](network.md#htons), [`ntohs()`](network.md#ntohs), [`htonl()`](network.md#htonl), [`ntohl()`](network.md#ntohl), [`in_addr`](network.md#in_addr), [`sockaddr_in`](network.md#sockaddr_in), [`sockaddr`](network.md#sockaddr), [`arpreq`](network.md#arpreq), [`hostent`](network.md#hostent), [`inet_aton()`](network.md#inet_aton), [`inet_ntoa()`](network.md#inet_ntoa), [`inet_ntoa_r()`](network.md#inet_ntoa_r), [`if_indextoname()`](network.md#if_indextoname), [`if_nametoindex()`](network.md#if_nametoindex), [`net_getpeername()`](network.md#net_getpeername)

**New constants:** `SO_CONTIMEO`, `SO_NO_CHECK`, `SOL_SOCKET`, `AF_UNSPEC`, `AF_INET`, `PF_INET`, `PF_UNSPEC`, `IPPROTO_IP`, `IPPROTO_TCP`, `IPPROTO_UDP`, `INADDR_ANY`, `INADDR_BROADCAST`, `MSG_DONTWAIT`, `IP_TOS`, `IP_TTL`, `IOCPARM_MASK`, `IOC_VOID`, `IOC_OUT`, `IOC_IN`, `IOC_INOUT`, `FIONREAD`, `FIONBIO`, `SIOCSHIWAT`, `SIOCGHIWAT`, `SIOCSLOWAT`, `SIOCGLOWAT`, `SIOCATMARK`, `SIOCSARP`, `SIOCGARP`, `SIOCDARP`, `POLLRDNORM`, `POLLRDBAND`, `POLLPRI`, `POLLWRNORM`, `POLLWRBAND`, `POLLERR`, `POLLHUP`, `POLLNVAL`, `POLLIN`, `POLLOUT`

**Changed:** [`if_config()`](network.md#if_config), [`if_configex()`](network.md#if_configex), [`net_get_mac_address()`](network.md#net_get_mac_address), [`net_write()`](network.md#net_write), [`net_send()`](network.md#net_send), [`net_sendto()`](network.md#net_sendto), [`net_recv()`](network.md#net_recv), [`net_recvfrom()`](network.md#net_recvfrom), [`net_read()`](network.md#net_read), [`net_getsockopt()`](network.md#net_getsockopt)

**Not in libogc2:** `_net_convert_error()`

## ogc/aram.h

**New:** [`AR_GetExpansionSize()`](aram.md#ar_getexpansionsize), [`AR_FormatDisk()`](aram.md#ar_formatdisk), [`__io_aram`](aram.md#variables)

**New constants:** `AR_ARAMEXPANSION`, `DEVICE_TYPE_GAMECUBE_ARAM`

## ogc/arqueue.h

**New:** [`ARQ_CheckInit()`](arqueue.md#arq_checkinit)

## ogc/audio.h

**New constants:** `AI_SAMPLERATE_96KHZ`

**Changed:** [`AUDIO_SetDSPSampleRate()`](audio.md#audio_setdspsamplerate)

## ogc/cache.h

**New:** [`DCTouchLoad()`](cache.md#dctouchload), [`DCBlockZero()`](cache.md#dcblockzero), [`DCBlockStore()`](cache.md#dcblockstore), [`DCBlockFlush()`](cache.md#dcblockflush), [`DCBlockInvalidate()`](cache.md#dcblockinvalidate), [`L2Enable()`](cache.md#l2enable), [`L2Disable()`](cache.md#l2disable), [`L2GlobalInvalidate()`](cache.md#l2globalinvalidate), [`L2SetDataOnly()`](cache.md#l2setdataonly), [`L2SetWriteThrough()`](cache.md#l2setwritethrough), [`LCIsEnable()`](cache.md#lcisenable)

**Changed:** [`DCFlushRange()`](cache.md#dcflushrange), [`DCStoreRange()`](cache.md#dcstorerange), [`ICSync()`](cache.md#icsync), [`ICBlockInvalidate()`](cache.md#icblockinvalidate), [`LCQueueWait()`](cache.md#lcqueuewait)

## ogc/card.h

**New:** [`CARD_GetMemSize()`](card.md#card_getmemsize)

**New constants:** `CARD_WORKAREA`

**Changed:** [`CARD_Write()`](card.md#card_write), [`CARD_WriteAsync()`](card.md#card_writeasync), [`CARD_GetBlockCount()`](card.md#card_getblockcount)

**Not in libogc2:** `CARD_WORKAREA_SIZE`, `card_direntry`, `CARD_GetStatusEx()`, `CARD_SetStatusEx()`, `CARD_GetSerialNo()`, `CARD_GetFreeBlocks()`

## ogc/cast.h

**Changed:** [`CAST_SetGQR2()`](cast.md#cast_setgqr2), [`CAST_SetGQR3()`](cast.md#cast_setgqr3), [`CAST_SetGQR4()`](cast.md#cast_setgqr4), [`CAST_SetGQR5()`](cast.md#cast_setgqr5), [`CAST_SetGQR6()`](cast.md#cast_setgqr6), [`CAST_SetGQR7()`](cast.md#cast_setgqr7), [`castu8f32()`](cast.md#castu8f32), [`castu16f32()`](cast.md#castu16f32), [`casts8f32()`](cast.md#casts8f32), [`casts16f32()`](cast.md#casts16f32), [`castf32u8()`](cast.md#castf32u8), [`castf32u16()`](cast.md#castf32u16), [`castf32s8()`](cast.md#castf32s8), [`castf32s16()`](cast.md#castf32s16)

**Not in libogc2:** `GQR_SCALE_MASK`, `__castu8f32()`, `__castu16f32()`, `__casts8f32()`, `__casts16f32()`, `__castf32u8()`, `__castf32u16()`, `__castf32s8()`, `__castf32s16()`

## ogc/conf.h

**Not in libogc2:** `CONF_PAD_ACTIVE_AND_OTHER`, `CONF_PAD_TOTAL`, `conf_pad_guest_device`, `conf_pad_guests`, `CONF_SaveChanges()`, `CONF_SetPadDevices()`, `CONF_GetPadGuestDevices()`, `CONF_SetPadGuestDevices()`

## ogc/consol.h

**New:** [`CON_EnableBarnacle()`](consol.md#con_enablebarnacle)

**Changed:** [`CON_Init()`](consol.md#con_init), [`CON_EnableGecko()`](consol.md#con_enablegecko)

## ogc/disc_io.h

**New:** [`FN_MEDIUM_ERASESECTORS`](disc_io.md#fn_medium_erasesectors), [`FN_MEDIUM_FLUSH`](disc_io.md#fn_medium_flush)

**New constants:** `FEATURE_MEDIUM_CANERASE`, `FEATURE_MEDIUM_CANFORMAT`, `FEATURE_GAMECUBE_PORT1`, `FEATURE_GAMECUBE_HSP`, `DISC_INTERFACE_CONST`

**Changed:** [`FEATURE_GAMECUBE_PORT2`](disc_io.md#other-constants), [`FEATURE_GAMECUBE_DVD`](disc_io.md#other-constants), [`FEATURE_WII_SD`](disc_io.md#other-constants), [`FEATURE_WII_USB`](disc_io.md#other-constants), [`FEATURE_WII_DVD`](disc_io.md#other-constants), [`sec_t`](disc_io.md#sec_t), [`FN_MEDIUM_STARTUP`](disc_io.md#fn_medium_startup), [`FN_MEDIUM_ISINSERTED`](disc_io.md#fn_medium_isinserted), [`FN_MEDIUM_READSECTORS`](disc_io.md#fn_medium_readsectors), [`FN_MEDIUM_WRITESECTORS`](disc_io.md#fn_medium_writesectors), [`FN_MEDIUM_SHUTDOWN`](disc_io.md#fn_medium_shutdown), [`DISC_INTERFACE`](disc_io.md#disc_interface)

**Not in libogc2:** `FN_MEDIUM_CLEARSTATUS`

## ogc/dsp.h

**New:** [`DSP_CheckInit()`](dsp.md#dsp_checkinit)

## ogc/dvd.h

**New:** [`dvdcmdbuf`](dvd.md#dvdcmdbuf), [`DVD_Resume()`](dvd.md#dvd_resume), [`DVD_ResetRequired()`](dvd.md#dvd_resetrequired), [`DVD_CheckDisk()`](dvd.md#dvd_checkdisk), [`DVD_ReadImm()`](dvd.md#dvd_readimm), [`DVD_ReadImmPrio()`](dvd.md#dvd_readimmprio), [`DVD_ReadImmAsync()`](dvd.md#dvd_readimmasync), [`DVD_ReadImmAsyncPrio()`](dvd.md#dvd_readimmasyncprio), [`DVD_WriteImm()`](dvd.md#dvd_writeimm), [`DVD_WriteImmPrio()`](dvd.md#dvd_writeimmprio), [`DVD_WriteImmAsync()`](dvd.md#dvd_writeimmasync), [`DVD_WriteImmAsyncPrio()`](dvd.md#dvd_writeimmasyncprio), [`DVD_ReadDma()`](dvd.md#dvd_readdma), [`DVD_ReadDmaPrio()`](dvd.md#dvd_readdmaprio), [`DVD_ReadDmaAsync()`](dvd.md#dvd_readdmaasync), [`DVD_ReadDmaAsyncPrio()`](dvd.md#dvd_readdmaasyncprio), [`DVD_WriteDma()`](dvd.md#dvd_writedma), [`DVD_WriteDmaPrio()`](dvd.md#dvd_writedmaprio), [`DVD_WriteDmaAsync()`](dvd.md#dvd_writedmaasync), [`DVD_WriteDmaAsyncPrio()`](dvd.md#dvd_writedmaasyncprio), [`DVD_GcodeRead()`](dvd.md#dvd_gcoderead), [`DVD_GcodeReadAsync()`](dvd.md#dvd_gcodereadasync), [`DVD_GcodeWrite()`](dvd.md#dvd_gcodewrite), [`DVD_GcodeWriteAsync()`](dvd.md#dvd_gcodewriteasync), [`DVD_StopMotor()`](dvd.md#dvd_stopmotor), [`DVD_StopMotorAsync()`](dvd.md#dvd_stopmotorasync), [`DVD_ReadAbs()`](dvd.md#dvd_readabs), [`DVD_ReadAbsPrio()`](dvd.md#dvd_readabsprio), [`DVD_ReadAbsAsync()`](dvd.md#dvd_readabsasync), [`DVD_SeekAbs()`](dvd.md#dvd_seekabs), [`DVD_SeekAbsPrio()`](dvd.md#dvd_seekabsprio), [`DVD_SeekAbsAsync()`](dvd.md#dvd_seekabsasync), [`DVD_CancelAsync()`](dvd.md#dvd_cancelasync), [`DVD_PrepareStreamAbs()`](dvd.md#dvd_preparestreamabs), [`DVD_PrepareStreamAbsAsync()`](dvd.md#dvd_preparestreamabsasync), [`DVD_CancelStream()`](dvd.md#dvd_cancelstream), [`DVD_CancelStreamAsync()`](dvd.md#dvd_cancelstreamasync), [`DVD_GetStreamErrorStatus()`](dvd.md#dvd_getstreamerrorstatus), [`DVD_GetStreamErrorStatusAsync()`](dvd.md#dvd_getstreamerrorstatusasync), [`DVD_GetStreamPlayAddr()`](dvd.md#dvd_getstreamplayaddr), [`DVD_GetStreamPlayAddrAsync()`](dvd.md#dvd_getstreamplayaddrasync), [`DVD_GetStreamStartAddr()`](dvd.md#dvd_getstreamstartaddr), [`DVD_GetStreamStartAddrAsync()`](dvd.md#dvd_getstreamstartaddrasync), [`DVD_GetStreamLength()`](dvd.md#dvd_getstreamlength), [`DVD_GetStreamLengthAsync()`](dvd.md#dvd_getstreamlengthasync), [`__io_gcode`](dvd.md#variables)

**New constants:** `DVD_STATE_PAUSING`, `DEVICE_TYPE_GAMECUBE_GCODE`

**Changed:** [`DVD_STATE_IGNORED`](dvd.md#dvd-state-codes), [`dvddiskid`](dvd.md#dvddiskid), [`dvdcmdblk`](dvd.md#dvdcmdblk), [`DVD_GetCmdBlockStatus()`](dvd.md#dvd_getcmdblockstatus), [`__io_gcdvd`](dvd.md#variables)

**Not in libogc2:** `DVD_ReadPrio()`, `DVD_SeekPrio()`

## ogc/es.h

**New:** [`ES_AddTitleTMD()`](es.md#es_addtitletmd)

**Changed:** [`tmd`](es.md#tmd), [`ES_GetTitleContents()`](es.md#es_gettitlecontents), [`ES_GetTMDView()`](es.md#es_gettmdview), [`ES_AddContentData()`](es.md#es_addcontentdata), [`ES_OpenTitleContent()`](es.md#es_opentitlecontent), [`ES_ReadContent()`](es.md#es_readcontent), [`ES_Encrypt()`](es.md#es_encrypt), [`ES_Decrypt()`](es.md#es_decrypt), [`ES_Sign()`](es.md#es_sign), [`ES_NextCert()`](es.md#es_nextcert)

**Not in libogc2:** `ES_KEY_NANDFS`, `ES_KEY_BACKUP`, `ES_KEY_KOREAN`, `ES_GetConsumptionCount()`, `ES_GetConsumption()`, `ES_DiGetTMDViewSize()`, `ES_DiGetTMDView()`, `ES_DiGetTicketView()`, `ES_DiVerifyWithTicketView()`, `ES_ExportTitleInit()`, `ES_ExportContentBegin()`, `ES_ExportContentData()`, `ES_ExportContentEnd()`, `ES_ExportTitleDone()`, `ES_ReimportTitleInit()`, `ES_VerifySign()`, `ES_CheckHasKoreanKey()`

## ogc/exi.h

**New:** [`EXI_LockEx()`](exi.md#exi_lockex), [`EXI_SelectEx()`](exi.md#exi_selectex), [`EXI_DeselectEx()`](exi.md#exi_deselectex), [`EXI_DmaEx()`](exi.md#exi_dmaex), [`EXI_GetIDEx()`](exi.md#exi_getidex), [`EXI_GetType()`](exi.md#exi_gettype), [`EXI_GetTypeString()`](exi.md#exi_gettypestring)

**New constants:** `EXI_SPEED64MHZ`, `EXI_SPEEDMAX`, `EXI_MEMCARDPRO`

**Not in libogc2:** `EXI_LockSync()`, `EXI_Transfer()`

## ogc/gu.h

**New:** [`c_guQuatScale()`](gu.md#c_guquatscale), [`c_guQuatDotProduct()`](gu.md#c_guquatdotproduct), [`ps_guQuatScale()`](gu.md#ps_guquatscale), [`ps_guQuatDotProduct()`](gu.md#ps_guquatdotproduct), [`ps_guMtxQuat()`](gu.md#ps_gumtxquat), [`guMtx44Concat()`](gu.md#gumtx44concat), [`guMtx44Transpose()`](gu.md#gumtx44transpose), [`guMtx44Trans()`](gu.md#gumtx44trans), [`guMtx44TransApply()`](gu.md#gumtx44transapply), [`guMtx44Scale()`](gu.md#gumtx44scale), [`guMtx44ScaleApply()`](gu.md#gumtx44scaleapply), [`guMtx44RotRad()`](gu.md#gumtx44rotrad), [`guMtx44RotTrig()`](gu.md#gumtx44rottrig), [`guMtx44RotAxisRad()`](gu.md#gumtx44rotaxisrad)

**New constants:** `guQuatScale`, `guQuatDotProduct`, `guQuatMtx`, `guMtxQuat`

**Changed:** [`guVector`](gu.md#guvector), [`guQuaternion`](gu.md#guquaternion), [`c_guVecNormalize()`](gu.md#c_guvecnormalize), [`ps_guVecNormalize()`](gu.md#ps_guvecnormalize), [`c_guMtxRotRad()`](gu.md#c_gumtxrotrad), [`c_guMtxRotTrig()`](gu.md#c_gumtxrottrig), [`c_guMtxRotAxisRad()`](gu.md#c_gumtxrotaxisrad), [`ps_guMtxRotRad()`](gu.md#ps_gumtxrotrad), [`ps_guMtxRotTrig()`](gu.md#ps_gumtxrottrig), [`ps_guMtxRotAxisRad()`](gu.md#ps_gumtxrotaxisrad)

**Not in libogc2:** `c_guMtx44Concat()`, `ps_guMtx44Concat()`

## ogc/gx_struct.h

**Changed:** [`GXRModeObj`](gx_struct.md#gxrmodeobj)

## ogc/gx.h

**New:** [`GX_FastCallDispList()`](gx.md#gx_fastcalldisplist), [`GX_FastBegin()`](gx.md#gx_fastbegin), [`GX_GetScissor()`](gx.md#gx_getscissor), [`GX_GetNumXfbLines()`](gx.md#gx_getnumxfblines), [`GX_GetTexObjTlut()`](gx.md#gx_gettexobjtlut), [`GX_GetTexObjLODAll()`](gx.md#gx_gettexobjlodall), [`GX_GetTexObjMinFilt()`](gx.md#gx_gettexobjminfilt), [`GX_GetTexObjMagFilt()`](gx.md#gx_gettexobjmagfilt), [`GX_GetTexObjMinLOD()`](gx.md#gx_gettexobjminlod), [`GX_GetTexObjMaxLOD()`](gx.md#gx_gettexobjmaxlod), [`GX_GetTexObjLODBias()`](gx.md#gx_gettexobjlodbias), [`GX_GetTexObjBiasClamp()`](gx.md#gx_gettexobjbiasclamp), [`GX_GetTexObjEdgeLOD()`](gx.md#gx_gettexobjedgelod), [`GX_GetTexObjMaxAniso()`](gx.md#gx_gettexobjmaxaniso), [`GX_GetTlutObjData()`](gx.md#gx_gettlutobjdata), [`GX_GetTlutObjFmt()`](gx.md#gx_gettlutobjfmt), [`GX_GetTlutObjNumEntries()`](gx.md#gx_gettlutobjnumentries), [`GX_GetTlutObjAll()`](gx.md#gx_gettlutobjall), [`GX_InitTlutObjData()`](gx.md#gx_inittlutobjdata), [`GX_ClearPixMetric()`](gx.md#gx_clearpixmetric), [`GX_ReadPixMetric()`](gx.md#gx_readpixmetric)

**New constants:** `GX_CLIP_REJECT_DISABLE`, `GX_COLOR_ZERO`, `GX_COLOR_NULL`, `GX_MAX_VTXFMT`, `GX_VA_PNMTXIDX`, `GX_VA_MAX_ATTR`, `GX_MAX_LIGHT`, `GX_LIGHT_NULL`, `GX_MAX_TEXCOORD`, `GX_TEXCOORD_NULL`, `GX_MAX_TLUTFMT`, `GX_MAX_TEXWRAPMODE`, `GX_CC_QUARTER`, `GX_CA_ONE`, `GX_MAX_KCOLOR`, `GX_TEV_KCSEL_8_8`, `GX_TEV_KCSEL_6_8`, `GX_TEV_KCSEL_4_8`, `GX_TEV_KCSEL_2_8`, `GX_TEV_KASEL_8_8`, `GX_TEV_KASEL_6_8`, `GX_TEV_KASEL_4_8`, `GX_TEV_KASEL_2_8`, `GX_COPY_MIPMAP`, `GX_COPY_NONE`, `GX_COPY_INTERLACED`

**Changed:** [`GX_COLORZERO`](gx-constants.md#color-channel-id), [`GX_COLORNULL`](gx-constants.md#color-channel-id), [`GX_MAXVTXFMT`](gx-constants.md#vertex-format-index), [`GX_VA_PTNMTXIDX`](gx-constants.md#vertex-attribute-array-type), [`GX_VA_MAXATTR`](gx-constants.md#vertex-attribute-array-type), [`GX_MAXLIGHT`](gx-constants.md#light-id), [`GX_LIGHTNULL`](gx-constants.md#light-id), [`GX_MAXCOORD`](gx-constants.md#texture-coordinate-slot), [`GX_TEXCOORDNULL`](gx-constants.md#texture-coordinate-slot), [`GX_TF_CI14`](gx-constants.md#texture-format), [`GX_TL_IA8`](gx-constants.md#texture-format), [`GX_TL_RGB565`](gx-constants.md#texture-format), [`GX_TL_RGB5A3`](gx-constants.md#texture-format), [`GX_MAXTEXWRAPMODE`](gx-constants.md#other-constants), [`GX_KCOLOR_MAX`](gx-constants.md#tev-constant-color-register), [`GX_TEV_KCSEL_1`](gx-constants.md#tev-constant-color-selection), [`GX_TEV_KCSEL_3_4`](gx-constants.md#tev-constant-color-selection), [`GX_TEV_KCSEL_1_2`](gx-constants.md#tev-constant-color-selection), [`GX_TEV_KCSEL_1_4`](gx-constants.md#tev-constant-color-selection), [`GX_TEV_KASEL_1`](gx-constants.md#tev-constant-alpha-selection), [`GX_TEV_KASEL_3_4`](gx-constants.md#tev-constant-alpha-selection), [`GX_TEV_KASEL_1_2`](gx-constants.md#tev-constant-alpha-selection), [`GX_TEV_KASEL_1_4`](gx-constants.md#tev-constant-alpha-selection), [`GX_MAX_VTXDESC`](gx-constants.md#other-constants), [`GX_MAX_VTXDESC_LISTSIZE`](gx-constants.md#other-constants), [`GX_MAX_VTXATTRFMT`](gx-constants.md#other-constants), [`GX_MAX_VTXATTRFMT_LISTSIZE`](gx-constants.md#other-constants), [`WGPipe`](gx.md#wgpipe), [`GXTexRegionCallback`](gx.md#gxtexregioncallback), [`GX_SetCPUFifo()`](gx.md#gx_setcpufifo), [`GX_SetGPFifo()`](gx.md#gx_setgpfifo), [`GX_LoadProjectionMtx()`](gx.md#gx_loadprojectionmtx), [`GX_SetArray()`](gx.md#gx_setarray), [`GX_SetVtxAttrFmtv()`](gx.md#gx_setvtxattrfmtv), [`GX_SetVtxDescv()`](gx.md#gx_setvtxdescv), [`GX_CallDispList()`](gx.md#gx_calldisplist), [`GX_AdjustForOverscan()`](gx.md#gx_adjustforoverscan), [`GX_LoadPosMtxImm()`](gx.md#gx_loadposmtximm), [`GX_LoadNrmMtxImm()`](gx.md#gx_loadnrmmtximm), [`GX_LoadNrmMtxImm3x3()`](gx.md#gx_loadnrmmtximm3x3), [`GX_LoadTexMtxImm()`](gx.md#gx_loadtexmtximm), [`GX_SetFogRangeAdj()`](gx.md#gx_setfograngeadj), [`GX_InitFogAdjTable()`](gx.md#gx_initfogadjtable), [`GX_SetIndTexMatrix()`](gx.md#gx_setindtexmatrix), [`GX_SetCopyFilter()`](gx.md#gx_setcopyfilter), [`GX_GetTexObjFmt()`](gx.md#gx_gettexobjfmt), [`GX_GetTexObjMipMap()`](gx.md#gx_gettexobjmipmap), [`GX_InvalidateTexRegion()`](gx.md#gx_invalidatetexregion), [`GX_LoadTexObj()`](gx.md#gx_loadtexobj), [`GX_LoadTlut()`](gx.md#gx_loadtlut), [`GX_LoadTexObjPreloaded()`](gx.md#gx_loadtexobjpreloaded), [`GX_PreloadEntireTexture()`](gx.md#gx_preloadentiretexture)

**Not in libogc2:** `GX_GetTexObjLOD()`, `GX_GetTexObjFilterMode()`

## ogc/ipc.h

**Not in libogc2:** `HW_IPC_PPCBASE`, `HW_IPC_PPCMSG`, `HW_IPC_PPCCTRL`, `HW_IPC_PPC_SEND`, `HW_IPC_PPC_MSG_ACK`, `HW_IPC_PPC_CTRL_ACK`, `HW_IPC_PPC_CTRL_REGS`

## ogc/irq.h

**New:** [`irq_handler_t`](irq.md#irq_handler_t)

**New constants:** `IM_NONE`, `IRQ_MEM0`, `IRQ_MEM1`, `IRQ_MEM2`, `IRQ_MEM3`, `IRQ_MEMADDRESS`, `IRQ_DSP_AI`, `IRQ_DSP_ARAM`, `IRQ_DSP_DSP`, `IRQ_AI`, `IRQ_EXI0_EXI`, `IRQ_EXI0_TC`, `IRQ_EXI0_EXT`, `IRQ_EXI1_EXI`, `IRQ_EXI1_TC`, `IRQ_EXI1_EXT`, `IRQ_EXI2_EXI`, `IRQ_EXI2_TC`, `IRQ_PI_CP`, `IRQ_PI_PETOKEN`, `IRQ_PI_PEFINISH`, `IRQ_PI_SI`, `IRQ_PI_DI`, `IRQ_PI_RSW`, `IRQ_PI_ERROR`, `IRQ_PI_VI`, `IRQ_PI_DEBUG`, `IRQ_PI_HSP`, `IRQ_PI_ACR`, `IRQ_MAX`, `IM_PI`, `IM_PI_ACR`

**Changed:** [`IRQ_Request()`](irq.md#irq_request), [`IRQ_Free()`](irq.md#irq_free), [`IRQ_GetHandler()`](irq.md#irq_gethandler), [`IRQ_Disable()`](irq.md#irq_disable), [`IRQ_Restore()`](irq.md#irq_restore), [`__MaskIrq()`](irq.md#__maskirq), [`__UnmaskIrq()`](irq.md#__unmaskirq)

**Not in libogc2:** `raw_irq_handler_t`

## ogc/lwp_watchdog.h

**New:** [`LWP_WD_ABS()`](lwp_watchdog.md#lwp_wd_abs), [`_wd_sync_level`](lwp_watchdog.md#variables), [`_wd_sync_count`](lwp_watchdog.md#variables), [`_wd_ticks_since_boot`](lwp_watchdog.md#variables), [`_wd_ticks_queue`](lwp_watchdog.md#variables), [`wd_service_routine`](lwp_watchdog.md#wd_service_routine), [`wd_cntrl`](lwp_watchdog.md#wd_cntrl), [`__lwp_watchdog_init()`](lwp_watchdog.md#__lwp_watchdog_init), [`__lwp_watchdog_settimer()`](lwp_watchdog.md#__lwp_watchdog_settimer), [`__lwp_wd_insert()`](lwp_watchdog.md#__lwp_wd_insert), [`__lwp_wd_remove()`](lwp_watchdog.md#__lwp_wd_remove), [`__lwp_wd_tickle()`](lwp_watchdog.md#__lwp_wd_tickle), [`__lwp_wd_adjust()`](lwp_watchdog.md#__lwp_wd_adjust)

**New constants:** `LWP_WD_INACTIVE`, `LWP_WD_INSERTED`, `LWP_WD_ACTIVE`, `LWP_WD_REMOVE`, `LWP_WD_FORWARD`, `LWP_WD_BACKWARD`, `LWP_WD_NOTIMEOUT`

**Not in libogc2:** `timespec_to_ticks()`

## ogc/lwp.h

**New:** [`LWP_ContinueThread()`](lwp.md#lwp_continuethread), [`LWP_GetThreadStackSize()`](lwp.md#lwp_getthreadstacksize), [`LWP_GetThreadPriority()`](lwp.md#lwp_getthreadpriority), [`LWP_ExitThread()`](lwp.md#lwp_exitthread), [`LWP_TimedJoinThread()`](lwp.md#lwp_timedjointhread), [`LWP_TryJoinThread()`](lwp.md#lwp_tryjointhread), [`LWP_DetachThread()`](lwp.md#lwp_detachthread), [`LWP_ThreadTimedSleep()`](lwp.md#lwp_threadtimedsleep)

**New constants:** `LWP_PRIO_LOWEST`, `LWP_PRIO_NORMAL`, `LWP_PRIO_TIME_CRITICAL`

**Changed:** [`LWP_SetThreadPriority()`](lwp.md#lwp_setthreadpriority), [`LWP_Reschedule()`](lwp.md#lwp_reschedule), [`LWP_CloseQueue()`](lwp.md#lwp_closequeue), [`LWP_ThreadSignal()`](lwp.md#lwp_threadsignal), [`LWP_ThreadBroadcast()`](lwp.md#lwp_threadbroadcast)

## ogc/machine/asm.h

**New:** [`THRM1_THRESHOLD()`](machine-asm.md#thrm1_threshold), [`THRM2_THRESHOLD()`](machine-asm.md#thrm2_threshold), [`THRM3_CALIBRATION()`](machine-asm.md#thrm3_calibration), [`THRM3_SITV()`](machine-asm.md#thrm3_sitv)

**New constants:** `LINK_REGISTER_CALLEE_UPDATE_ROOM`, `EXCEPTION_NUMBER`, `SRR0_OFFSET`, `SRR1_OFFSET`, `GPR0_OFFSET`, `GPR1_OFFSET`, `GPR2_OFFSET`, `GPR3_OFFSET`, `GPR4_OFFSET`, `GPR5_OFFSET`, `GPR6_OFFSET`, `GPR7_OFFSET`, `GPR8_OFFSET`, `GPR9_OFFSET`, `GPR10_OFFSET`, `GPR11_OFFSET`, `GPR12_OFFSET`, `GPR13_OFFSET`, `GPR14_OFFSET`, `GPR15_OFFSET`, `GPR16_OFFSET`, `GPR17_OFFSET`, `GPR18_OFFSET`, `GPR19_OFFSET`, `GPR20_OFFSET`, `GPR21_OFFSET`, `GPR22_OFFSET`, `GPR23_OFFSET`, `GPR24_OFFSET`, `GPR25_OFFSET`, `GPR26_OFFSET`, `GPR27_OFFSET`, `GPR28_OFFSET`, `GPR29_OFFSET`, `GPR30_OFFSET`, `GPR31_OFFSET`, `GQR0_OFFSET`, `GQR1_OFFSET`, `GQR2_OFFSET`, `GQR3_OFFSET`, `GQR4_OFFSET`, `GQR5_OFFSET`, `GQR6_OFFSET`, `GQR7_OFFSET`, `CR_OFFSET`, `LR_OFFSET`, `CTR_OFFSET`, `XER_OFFSET`, `MSR_OFFSET`, `DABR_OFFSET`, `STATE_OFFSET`, `MODE_OFFSET`, `FPR0_OFFSET`, `FPR1_OFFSET`, `FPR2_OFFSET`, `FPR3_OFFSET`, `FPR4_OFFSET`, `FPR5_OFFSET`, `FPR6_OFFSET`, `FPR7_OFFSET`, `FPR8_OFFSET`, `FPR9_OFFSET`, `FPR10_OFFSET`, `FPR11_OFFSET`, `FPR12_OFFSET`, `FPR13_OFFSET`, `FPR14_OFFSET`, `FPR15_OFFSET`, `FPR16_OFFSET`, `FPR17_OFFSET`, `FPR18_OFFSET`, `FPR19_OFFSET`, `FPR20_OFFSET`, `FPR21_OFFSET`, `FPR22_OFFSET`, `FPR23_OFFSET`, `FPR24_OFFSET`, `FPR25_OFFSET`, `FPR26_OFFSET`, `FPR27_OFFSET`, `FPR28_OFFSET`, `FPR29_OFFSET`, `FPR30_OFFSET`, `FPR31_OFFSET`, `FPSCR_OFFSET`, `PSFPR0_OFFSET`, `PSFPR1_OFFSET`, `PSFPR2_OFFSET`, `PSFPR3_OFFSET`, `PSFPR4_OFFSET`, `PSFPR5_OFFSET`, `PSFPR6_OFFSET`, `PSFPR7_OFFSET`, `PSFPR8_OFFSET`, `PSFPR9_OFFSET`, `PSFPR10_OFFSET`, `PSFPR11_OFFSET`, `PSFPR12_OFFSET`, `PSFPR13_OFFSET`, `PSFPR14_OFFSET`, `PSFPR15_OFFSET`, `PSFPR16_OFFSET`, `PSFPR17_OFFSET`, `PSFPR18_OFFSET`, `PSFPR19_OFFSET`, `PSFPR20_OFFSET`, `PSFPR21_OFFSET`, `PSFPR22_OFFSET`, `PSFPR23_OFFSET`, `PSFPR24_OFFSET`, `PSFPR25_OFFSET`, `PSFPR26_OFFSET`, `PSFPR27_OFFSET`, `PSFPR28_OFFSET`, `PSFPR29_OFFSET`, `PSFPR30_OFFSET`, `PSFPR31_OFFSET`, `EXCEPTION_FRAME_END`, `ECID0`, `ECID1`, `ECID2`, `ECID3`, `DSISR_NOHPTE`, `DSISR_ST`, `DSISR_DABR`, `DSISR_EAR`, `SRR1_DMA`, `SRR1_L2DP`, `SRR1_MCPIN`, `SRR1_TEA`, `SRR1_DP`, `SRR1_AP`, `SRR1_ISI_NOHPTE`, `SRR1_PRG_FPE`, `SRR1_PRG_ILL`, `SRR1_PRG_PRIV`, `SRR1_PRG_TRAP`, `THRM1_TIN`, `THRM1_TIV`, `THRM1_THRESHOLD_MASK`, `THRM1_TID`, `THRM1_TIE`, `THRM1_V`, `THRM2_TIN`, `THRM2_TIV`, `THRM2_THRESHOLD_MASK`, `THRM2_TID`, `THRM2_TIE`, `THRM2_V`, `THRM3_CALIBRATION_MASK`, `THRM3_SITV_MASK`, `THRM3_E`

**Changed:** [`MSR_POW`](machine-asm.md#other-constants), [`MSR_ILE`](machine-asm.md#other-constants), [`MSR_EE`](machine-asm.md#other-constants), [`MSR_PR`](machine-asm.md#other-constants), [`MSR_FP`](machine-asm.md#other-constants), [`MSR_ME`](machine-asm.md#other-constants), [`MSR_FE0`](machine-asm.md#other-constants), [`MSR_SE`](machine-asm.md#other-constants), [`MSR_BE`](machine-asm.md#other-constants), [`MSR_FE1`](machine-asm.md#other-constants), [`MSR_IP`](machine-asm.md#other-constants), [`MSR_IR`](machine-asm.md#other-constants), [`MSR_DR`](machine-asm.md#other-constants), [`MSR_PM`](machine-asm.md#other-constants), [`MSR_RI`](machine-asm.md#other-constants), [`MSR_LE`](machine-asm.md#other-constants)

## ogc/machine/processor.h

**New:** [`_isync()`](machine-processor.md#_isync), [`ppchalt()`](machine-processor.md#ppchalt), [`mfmsr()`](machine-processor.md#mfmsr), [`mtmsr()`](machine-processor.md#mtmsr), [`mfspr()`](machine-processor.md#mfspr), [`mtspr()`](machine-processor.md#mtspr), [`mfthrm1()`](machine-processor.md#mfthrm1), [`mtthrm1()`](machine-processor.md#mtthrm1), [`mfthrm2()`](machine-processor.md#mfthrm2), [`mtthrm2()`](machine-processor.md#mtthrm2), [`mfthrm3()`](machine-processor.md#mfthrm3), [`mtthrm3()`](machine-processor.md#mtthrm3), [`__lswi()`](machine-processor.md#__lswi), [`__lsdi()`](machine-processor.md#__lsdi), [`__lswx()`](machine-processor.md#__lswx), [`__lsdx()`](machine-processor.md#__lsdx), [`__stswi()`](machine-processor.md#__stswi), [`__stsdi()`](machine-processor.md#__stsdi), [`__stswx()`](machine-processor.md#__stswx), [`__stsdx()`](machine-processor.md#__stsdx), [`_CPU_MSR_GET()`](machine-processor.md#_cpu_msr_get), [`_CPU_MSR_SET()`](machine-processor.md#_cpu_msr_set), [`_CPU_ISR_Enable()`](machine-processor.md#_cpu_isr_enable), [`_CPU_FPR_Enable()`](machine-processor.md#_cpu_fpr_enable), [`_CPU_FPR_Disable()`](machine-processor.md#_cpu_fpr_disable), [`cntlzd()`](machine-processor.md#cntlzd), [`writef32()`](machine-processor.md#writef32)

**Changed:** [`__lhbrx()`](machine-processor.md#__lhbrx), [`__lwbrx()`](machine-processor.md#__lwbrx), [`__sthbrx()`](machine-processor.md#__sthbrx), [`__stwbrx()`](machine-processor.md#__stwbrx)

## ogc/message.h

**New:** [`MQ_TimedSend()`](message.md#mq_timedsend), [`MQ_TimedJam()`](message.md#mq_timedjam), [`MQ_TimedReceive()`](message.md#mq_timedreceive)

**Changed:** [`MQ_Close()`](message.md#mq_close)

**Not in libogc2:** `MQ_ERROR_SUCCESSFUL`, `MQ_ERROR_TOOMANY`

## ogc/mutex.h

**New:** [`LWP_MutexTimedLock()`](mutex.md#lwp_mutextimedlock)

## ogc/pad.h

**New:** [`PAD_CHAN_BIT()`](pad.md#pad_chan_bit), [`PAD_ControlAllMotors()`](pad.md#pad_controlallmotors), [`PAD_SetAnalogMode()`](pad.md#pad_setanalogmode), [`PAD_SetSamplingRate()`](pad.md#pad_setsamplingrate), [`PAD_GetOrigin()`](pad.md#pad_getorigin), [`PAD_GetAnalogMode()`](pad.md#pad_getanalogmode), [`PAD_GetSpec()`](pad.md#pad_getspec), [`PAD_GetType()`](pad.md#pad_gettype), [`PAD_IsBarrel()`](pad.md#pad_isbarrel), [`PAD_StickDeltaX()`](pad.md#pad_stickdeltax), [`PAD_StickDeltaY()`](pad.md#pad_stickdeltay), [`PAD_SubStickDeltaX()`](pad.md#pad_substickdeltax), [`PAD_SubStickDeltaY()`](pad.md#pad_substickdeltay), [`PAD_AnalogA()`](pad.md#pad_analoga), [`PAD_AnalogB()`](pad.md#pad_analogb), [`PAD_BarrelMic()`](pad.md#pad_barrelmic)

**New constants:** `PAD_BUTTON_Z`, `PAD_BUTTON_R`, `PAD_BUTTON_L`, `PAD_BUTTON_ALL`, `PAD_BUTTON_BLUE_MINUS`, `PAD_BUTTON_BLUE_DOWN`, `PAD_BUTTON_BLUE_SQUARE`, `PAD_BUTTON_BLUE_LEFT`, `PAD_BUTTON_ORANGE_DOWN`, `PAD_BUTTON_ORANGE_SQUARE`, `PAD_BUTTON_ORANGE_UP`, `PAD_BUTTON_ORANGE_PLUS`, `PAD_BUTTON_ORANGE_RIGHT`, `PAD_BUTTON_BLUE_UP`, `PADEX_STICK_LEFT`, `PADEX_STICK_RIGHT`, `PADEX_STICK_DOWN`, `PADEX_STICK_UP`, `PADEX_SUBSTICK_LEFT`, `PADEX_SUBSTICK_RIGHT`, `PADEX_SUBSTICK_DOWN`, `PADEX_SUBSTICK_UP`, `PADEX_BUTTON_C_LEFT`, `PADEX_BUTTON_C_RIGHT`, `PADEX_BUTTON_C_DOWN`, `PADEX_BUTTON_C_UP`, `PADEX_TRIGGER_R`, `PADEX_TRIGGER_L`, `PADEX_ANALOG_A`, `PADEX_ANALOG_B`, `PADEX_BUTTON_BLUE_LEFT`, `PADEX_BUTTON_BLUE_SQUARE`, `PADEX_BUTTON_BLUE_DOWN`, `PADEX_BUTTON_BLUE_UP`, `PADEX_BUTTON_BLUE_MINUS`, `PADEX_BUTTON_ORANGE_PLUS`, `PADEX_BUTTON_ORANGE_SQUARE`, `PADEX_BUTTON_ORANGE_RIGHT`, `PADEX_BUTTON_ORANGE_DOWN`, `PADEX_BUTTON_ORANGE_UP`, `PADEX_BARREL_LEFT`, `PADEX_BARREL_RIGHT`, `PADEX_BARREL_MIC`, `PADEX_MOUSE_LEFT`, `PADEX_MOUSE_RIGHT`, `PADEX_STEERING_LEFT`, `PADEX_STEERING_RIGHT`, `PADEX_PEDAL_GAS`, `PADEX_PEDAL_BRAKE`, `PADEX_PADDLE_LEFT`, `PADEX_PADDLE_RIGHT`, `PAD_MouseX`, `PAD_MouseY`, `PAD_SteeringDelta`, `PAD_Steering`, `PAD_PedalGas`, `PAD_PedalBrake`, `PAD_PaddleLeft`, `PAD_PaddleRight`

**Changed:** [`PAD_TRIGGER_Z`](pad.md#other-constants), [`PAD_TRIGGER_R`](pad.md#other-constants), [`PAD_TRIGGER_L`](pad.md#other-constants), [`PAD_ButtonsUp()`](pad.md#pad_buttonsup), [`PAD_ButtonsDown()`](pad.md#pad_buttonsdown), [`PAD_ButtonsHeld()`](pad.md#pad_buttonsheld), [`PAD_StickX()`](pad.md#pad_stickx), [`PAD_StickY()`](pad.md#pad_sticky), [`PAD_SubStickX()`](pad.md#pad_substickx), [`PAD_SubStickY()`](pad.md#pad_substicky), [`PAD_TriggerL()`](pad.md#pad_triggerl), [`PAD_TriggerR()`](pad.md#pad_triggerr)

## ogc/semaphore.h

**New:** [`LWP_SemTimedWait()`](semaphore.md#lwp_semtimedwait), [`LWP_SemTryWait()`](semaphore.md#lwp_semtrywait)

## ogc/si.h

**New:** [`SI_GetTypeString()`](si.md#si_gettypestring)

## ogc/system.h

**New:** [`SYS_VirtualToCached()`](system.md#sys_virtualtocached), [`SYS_VirtualToUncached()`](system.md#sys_virtualtouncached), [`SYS_IsDMAAddress()`](system.md#sys_isdmaaddress), [`SYS_GetBusFrequency()`](system.md#sys_getbusfrequency), [`SYS_GetCoreMultiplier()`](system.md#sys_getcoremultiplier), [`SYS_GetCoreFrequency()`](system.md#sys_getcorefrequency), [`SYS_GetCoreTemperature()`](system.md#sys_getcoretemperature), [`SYS_GetTAUCalibration()`](system.md#sys_gettaucalibration), [`SYS_SetTAUCalibration()`](system.md#sys_settaucalibration), [`SYS_GetBootMode()`](system.md#sys_getbootmode), [`SYS_SetBootMode()`](system.md#sys_setbootmode), [`SYS_GetBoardConfig()`](system.md#sys_getboardconfig), [`SYS_GetConsoleType()`](system.md#sys_getconsoletype), [`SYS_SetFontEncoding()`](system.md#sys_setfontencoding), [`SYS_GetFontWidth()`](system.md#sys_getfontwidth), [`SYS_SwitchFiber()`](system.md#sys_switchfiber), [`SYS_SwitchFiberEx()`](system.md#sys_switchfiberex), [`SYS_AllocArenaMem1Lo()`](system.md#sys_allocarenamem1lo), [`SYS_AllocArenaMem1Hi()`](system.md#sys_allocarenamem1hi), [`SYS_GetPhysicalMem1Size()`](system.md#sys_getphysicalmem1size), [`SYS_GetSimulatedMem1Size()`](system.md#sys_getsimulatedmem1size), [`SYS_GetFlipperRevision()`](system.md#sys_getflipperrevision), [`SYS_AllocArenaMem2Lo()`](system.md#sys_allocarenamem2lo), [`SYS_AllocArenaMem2Hi()`](system.md#sys_allocarenamem2hi), [`SYS_GetPhysicalMem2Size()`](system.md#sys_getphysicalmem2size), [`SYS_GetSimulatedMem2Size()`](system.md#sys_getsimulatedmem2size), [`SYS_Reportv()`](system.md#sys_reportv), [`SYS_EnableGecko()`](system.md#sys_enablegecko)

**New constants:** `SYS_PHYSICAL_MASK`, `SYS_CONSOLE_MASK`, `SYS_CONSOLE_RETAIL`, `SYS_CONSOLE_DEVELOPMENT`, `SYS_CONSOLE_TDEV`, `SYS_CONSOLE_RETAIL_HW1`, `SYS_CONSOLE_RETAIL_HW2`, `SYS_CONSOLE_RETAIL_HW3`, `SYS_CONSOLE_EMULATOR`, `SYS_CONSOLE_DEVELOPMENT_HW1`, `SYS_CONSOLE_DEVELOPMENT_HW2`, `SYS_CONSOLE_DEVELOPMENT_HW3`, `SYS_CONSOLE_TDEV_HW1`, `SYS_CONSOLE_TDEV_HW2`, `SYS_CONSOLE_TDEV_HW3`, `SYS_CONSOLE_RETAIL_ES1_0`, `SYS_CONSOLE_RETAIL_ES1_1`, `SYS_CONSOLE_RETAIL_ES1_2`, `SYS_CONSOLE_RETAIL_ES2_0`, `SYS_CONSOLE_RETAIL_ES2_1`, `SYS_CONSOLE_RETAIL_ES3_0`, `SYS_CONSOLE_RETAIL_ES3_1`, `SYS_CONSOLE_ARCADE`, `SYS_CONSOLE_NDEV_ES1_0`, `SYS_CONSOLE_NDEV_ES1_1`, `SYS_CONSOLE_NDEV_ES1_2`, `SYS_CONSOLE_NDEV_ES2_0`, `SYS_CONSOLE_NDEV_ES2_1`, `SYS_CONSOLE_NDEV_ES3_0`, `SYS_CONSOLE_NDEV_ES3_1`, `SYS_BOOT_DEVELOPMENT`, `SYS_BOOT_PRODUCTION`, `SYS_LANG_JAPANESE`, `SYS_LANG_ENGLISH_US`, `SYS_FONTENC_ANSI`, `SYS_FONTENC_SJIS`, `SYS_AllocArenaMemLo`, `SYS_AllocArenaMemHi`, `SYS_GetPhysicalMemSize`, `SYS_GetSimulatedMemSize`

**Changed:** [`syssramex`](system.md#syssramex), [`resetcallback`](system.md#resetcallback), [`SYS_AllocateFramebuffer()`](system.md#sys_allocateframebuffer), [`SYS_GetFontEncoding()`](system.md#sys_getfontencoding), [`SYS_Report()`](system.md#sys_report)

**Not in libogc2:** `SYS_SetTimeslice()`, `SYS_DoPowerCB()`, `SYS_Time()`, `DietPrintFn`, `dietPrintSetFunc()`, `dietPrintV()`

## ogc/tpl.h

**New:** [`TPL_OpenTPLFromHandle()`](tpl.md#tpl_opentplfromhandle)

**Changed:** [`TPLFile`](tpl.md#tplfile)

**Not in libogc2:** `FHANDLE`

## ogc/usb.h

**Not in libogc2:** `USB_SUBCLASS_NONE`, `USB_PROTOCOL_NONE`, `USB_DT_MINREPORT_SIZE`, `USB_GetReportDescriptorSize()`, `USB_GetReportDescriptor()`

## ogc/usbgecko.h

**New:** [`usb_checkrecv()`](usbgecko.md#usb_checkrecv), [`usb_checksend()`](usbgecko.md#usb_checksend)

## ogc/usbstorage.h

**Changed:** [`usbstorage_handle`](usbstorage.md#usbstorage_handle), [`USBStorage_ReadCapacity()`](usbstorage.md#usbstorage_readcapacity), [`USBStorage_Read()`](usbstorage.md#usbstorage_read), [`USBStorage_Write()`](usbstorage.md#usbstorage_write)

**Not in libogc2:** `__io_usbstorage_sector_size`

## ogc/video_types.h

**New:** [`TVNtsc240DsVf`](video_types.md#variables), [`TVNtsc240IntDf`](video_types.md#variables), [`TVMpal240DsVf`](video_types.md#variables), [`TVMpal240IntDf`](video_types.md#variables), [`TVPal264DsVf`](video_types.md#variables), [`TVPal288DsScale`](video_types.md#variables), [`TVPal288DsVfScale`](video_types.md#variables), [`TVPal288DsAaScale`](video_types.md#variables), [`TVPal264IntDf`](video_types.md#variables), [`TVPal288IntScale`](video_types.md#variables), [`TVPal288IntDfScale`](video_types.md#variables), [`TVPal576IntScale`](video_types.md#variables), [`TVPal576ProgSoftScale`](video_types.md#variables), [`TVEurgb60Hz240DsVf`](video_types.md#variables), [`TVEurgb60Hz240IntDf`](video_types.md#variables)

**New constants:** `VI_3D`, `VI_XFBMODE_DF_ABOVE`, `VI_XFBMODE_DF_BELOW`, `VI_XFBMODE_AF`, `VI_XFBMODE_PSF`, `VI_FRAME`, `VI_TVMODE_NTSC_3D`, `VI_TVMODE_DEBUG_PAL_PROG`

**Not in libogc2:** `VI_MAX_WIDTH_DEBUG`, `VI_MAX_HEIGHT_DEBUG`, `VI_TVMODE_DEBUG_PROG`, `TVRgb480Prog`, `TVRgb480ProgSoft`, `TVRgb480ProgAa`

## ogc/video.h

**New:** [`VIDEO_Set3D()`](video.md#video_set3d), [`VIDEO_GetRetraceCount()`](video.md#video_getretracecount), [`VIDEO_GetRetraceRate()`](video.md#video_getretracerate), [`VIDEO_GetScanMode()`](video.md#video_getscanmode), [`VIDEO_GetAspectRatio()`](video.md#video_getaspectratio), [`VIDEO_ConfigurePan()`](video.md#video_configurepan), [`VIDEO_GetFrameBufferPan()`](video.md#video_getframebufferpan), [`VIDEO_WaitForRetrace()`](video.md#video_waitforretrace), [`VIDEO_WaitForFlush()`](video.md#video_waitforflush), [`VIDEO_SetAdjustingValues()`](video.md#video_setadjustingvalues), [`VIDEO_GetAdjustingValues()`](video.md#video_getadjustingvalues), [`VIDEO_EnablePositionInterrupt()`](video.md#video_enablepositioninterrupt), [`VIDEO_DisablePositionInterrupt()`](video.md#video_disablepositioninterrupt)

**Changed:** [`VIRetraceCallback`](video.md#viretracecallback), [`VIPositionCallback`](video.md#vipositioncallback), [`VIDEO_Configure()`](video.md#video_configure), [`VIDEO_GetFrameBufferSize()`](video.md#video_getframebuffersize), [`VIDEO_ClearFrameBuffer()`](video.md#video_clearframebuffer)

**Not in libogc2:** `VIDEO_GetVideoScanMode()`

## ogcsys.h

**New constants:** `TB_SECSPERHR`, `TB_SECSPERYR`

**Changed:** [`TB_BUS_CLOCK`](ogcsys.md#other-constants), [`TB_CORE_CLOCK`](ogcsys.md#other-constants), [`TB_SECSPERDAY`](ogcsys.md#other-constants)

**Not in libogc2:** `TB_SECSPERNYR`

## sdcard/card_io.h

**New:** [`OEM_APPLICATION_ID()`](sdcard-card_io.md#oem_application_id), [`PRODUCT_NAME()`](sdcard-card_io.md#product_name), [`PRODUCT_REVISION()`](sdcard-card_io.md#product_revision), [`PRODUCT_SERIAL_NUMBER()`](sdcard-card_io.md#product_serial_number), [`MANUFACTURING_DATE()`](sdcard-card_io.md#manufacturing_date), [`CSD_STRUCTURE()`](sdcard-card_io.md#csd_structure), [`TRAN_SPEED()`](sdcard-card_io.md#tran_speed), [`CCC()`](sdcard-card_io.md#ccc), [`C_SIZE1()`](sdcard-card_io.md#c_size1), [`C_SIZE2()`](sdcard-card_io.md#c_size2), [`PERM_WRITE_PROTECT()`](sdcard-card_io.md#perm_write_protect), [`TMP_WRITE_PROTECT()`](sdcard-card_io.md#tmp_write_protect), [`DAT_BUS_WIDTH()`](sdcard-card_io.md#dat_bus_width), [`SECURED_MODE()`](sdcard-card_io.md#secured_mode), [`SECURE_CMD_STATUS()`](sdcard-card_io.md#secure_cmd_status), [`SD_CARD_TYPE()`](sdcard-card_io.md#sd_card_type), [`SIZE_OF_PROTECTED_AREA()`](sdcard-card_io.md#size_of_protected_area), [`SPEED_CLASS()`](sdcard-card_io.md#speed_class), [`PERFORMANCE_MOVE()`](sdcard-card_io.md#performance_move), [`AU_SIZE()`](sdcard-card_io.md#au_size), [`ERASE_SIZE()`](sdcard-card_io.md#erase_size), [`ERASE_TIMEOUT()`](sdcard-card_io.md#erase_timeout), [`ERASE_OFFSET()`](sdcard-card_io.md#erase_offset), [`UHS_SPEED_GRADE()`](sdcard-card_io.md#uhs_speed_grade), [`UHS_AU_SIZE()`](sdcard-card_io.md#uhs_au_size), [`VIDEO_SPEED_CLASS()`](sdcard-card_io.md#video_speed_class), [`VSC_AU_SIZE()`](sdcard-card_io.md#vsc_au_size), [`SUS_ADDR()`](sdcard-card_io.md#sus_addr), [`APP_PERF_CLASS()`](sdcard-card_io.md#app_perf_class), [`PERFORMANCE_ENHANCE()`](sdcard-card_io.md#performance_enhance), [`WP_UPC_SUPPORT()`](sdcard-card_io.md#wp_upc_support), [`BOOT_PARTITION_SUPPORT()`](sdcard-card_io.md#boot_partition_support), [`DISCARD_SUPPORT()`](sdcard-card_io.md#discard_support), [`FULE_SUPPORT()`](sdcard-card_io.md#fule_support), [`g_CardStatus`](sdcard-card_io.md#variables), [`g_mCode`](sdcard-card_io.md#variables), [`g_dCode`](sdcard-card_io.md#variables), [`sdgecko_enableCRC()`](sdcard-card_io.md#sdgecko_enablecrc), [`sdgecko_readSector()`](sdcard-card_io.md#sdgecko_readsector), [`sdgecko_writeSector()`](sdcard-card_io.md#sdgecko_writesector), [`sdgecko_insertedCB()`](sdcard-card_io.md#sdgecko_insertedcb), [`sdgecko_ejectedCB()`](sdcard-card_io.md#sdgecko_ejectedcb), [`sdgecko_getDevice()`](sdcard-card_io.md#sdgecko_getdevice), [`sdgecko_setDevice()`](sdcard-card_io.md#sdgecko_setdevice), [`sdgecko_getPageSize()`](sdcard-card_io.md#sdgecko_getpagesize), [`sdgecko_setPageSize()`](sdcard-card_io.md#sdgecko_setpagesize), [`sdgecko_getTransferMode()`](sdcard-card_io.md#sdgecko_gettransfermode), [`sdgecko_isInserted()`](sdcard-card_io.md#sdgecko_isinserted), [`sdgecko_isInitialized()`](sdcard-card_io.md#sdgecko_isinitialized)

**Changed:** [`sdgecko_getAddressingType()`](sdcard-card_io.md#sdgecko_getaddressingtype)

**Not in libogc2:** `card_addressing_type_t`

## sdcard/gcsd.h

**New:** [`DEVICE_TYPE_GAMECUBE_SD()`](sdcard-gcsd.md#device_type_gamecube_sd), [`get_io_gcsda()`](sdcard-gcsd.md#get_io_gcsda), [`get_io_gcsdb()`](sdcard-gcsd.md#get_io_gcsdb), [`get_io_gcsd2()`](sdcard-gcsd.md#get_io_gcsd2)

**Changed:** [`__io_gcsda`](sdcard-gcsd.md#variables), [`__io_gcsdb`](sdcard-gcsd.md#variables), [`__io_gcsd2`](sdcard-gcsd.md#variables)

**Not in libogc2:** `DEVICE_TYPE_GC_SD`

## sdcard/wiisd_io.h

**Changed:** [`DEVICE_TYPE_WII_SD`](sdcard-wiisd_io.md#other-constants), [`__io_wiisd`](sdcard-wiisd_io.md#variables)

## smb.h

**Changed:** [`SMBDIRENTRY`](smb.md#smbdirentry)

## sys/mkdev.h

**New:** [`makedev()`](sys-mkdev.md#makedev)

**Changed:** [`MINORBITS`](sys-mkdev.md#other-constants)

**Not in libogc2:** `mkdev()`

## wiikeyboard/wsksymdef.h

**New constants:** `KS_dead_caron`, `KS_f21`, `KS_f22`, `KS_f23`, `KS_f24`, `KS_F21`, `KS_F22`, `KS_F23`, `KS_F24`, `KS_Backtab`, `KS_Cmd_Sleep`, `KS_Cmd_KbdBacklightToggle`, `KS_Cmd_KbdBacklightUp`, `KS_Cmd_KbdBacklightDown`, `KB_IS`, `KB_EE`, `KB_NOENCODING`, `KB_COLEMAK`, `KB_DEFAULT`

**Changed:** [`KS_Odoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_odoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Udoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_udoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YO`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YEUKR`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_IUKR`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YI`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_A`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_BE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_VE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_GE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_DE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_IE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ZHE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ZE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_I`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ISHORT`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_KA`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_EL`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_EM`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_EN`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_O`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_PE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ER`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ES`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_TE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_U`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_EF`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_HA`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_TSE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_CHE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_SHA`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_SCHA`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_HSIGHN`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YERU`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_SSIGHN`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_E`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YU`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_YA`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_a`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_be`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ge`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_de`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ie`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_zhe`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ze`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_i`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ishort`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ka`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_el`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_em`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_en`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_o`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_pe`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_er`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_es`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_te`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_u`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ef`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ha`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_tse`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_che`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_sha`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_scha`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_hsighn`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_yeru`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ssighn`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_e`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_yu`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_ya`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_yo`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_yeukr`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_iukr`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_yi`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_GHEUKR`](wiikeyboard-wsksymdef.md#other-constants), [`KS_Cyrillic_gheukr`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Abreve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_abreve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Aogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_aogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Cacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_cacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Ccaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_ccaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Dcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_dcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Dstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_dstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Eogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_eogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Ecaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_ecaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Lacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_lacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Lcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_lcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Lstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_lstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Nacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_nacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Ncaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Odoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_odoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Racute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_racute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Rcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_rcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Sacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_sacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Scedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_scedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Scaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_scaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Tcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_tcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Tcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_tcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Uring`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_uring`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Udoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_udoubleacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Zacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_zacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Zdotabove`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_zdotabove`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_Zcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_zcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_caron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_breve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_dotabove`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_ogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L2_dblacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_Gbreve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_gbreve`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_Idotabove`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_idotless`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_Scedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L5_scedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_rightdblquot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_dbllow9quot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Ostroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Rcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_AE`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_leftdblquot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_ostroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_rcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_ae`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Aogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Iogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Amacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Cacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Eogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Emacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Ccaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Zacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Edot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Gcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Kcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Imacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Lcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Scaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Nacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Ncedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Omacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Uogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Lstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Sacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Umacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Zdot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_Zcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_aogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_iogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_amacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_cacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_eogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_emacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_ccaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_zacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_edot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_gcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_kcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_imacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_lcedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_scaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_nacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_ncedilla`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_omacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_uogonek`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_lstroke`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_sacute`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_umacron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_zdot`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_zcaron`](wiikeyboard-wsksymdef.md#other-constants), [`KS_L7_rightsnglquot`](wiikeyboard-wsksymdef.md#other-constants), [`KB_NODEAD`](wiikeyboard-wsksymdef.md#other-constants), [`KB_DECLK`](wiikeyboard-wsksymdef.md#other-constants), [`KB_LK401`](wiikeyboard-wsksymdef.md#other-constants), [`KB_SWAPCTRLCAPS`](wiikeyboard-wsksymdef.md#other-constants), [`KB_DVORAK`](wiikeyboard-wsksymdef.md#other-constants), [`KB_METAESC`](wiikeyboard-wsksymdef.md#other-constants), [`KB_APPLE`](wiikeyboard-wsksymdef.md#other-constants), [`KB_ENCTAB`](wiikeyboard-wsksymdef.md#other-constants), [`KB_VARTAB`](wiikeyboard-wsksymdef.md#other-constants)

**Not in libogc2:** `KB_IOPENER`, `KB_MACHDEP`

## wiiuse/wiiuse.h

**New:** [`wiiuse_register()`](wiiuse-wiiuse.md#wiiuse_register)

**Changed:** [`WIIMOTE_BUTTON_LEFT`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_RIGHT`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_DOWN`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_UP`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_PLUS`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ZACCEL_BIT4`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ZACCEL_BIT5`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_UNKNOWN`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_TWO`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ONE`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_B`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_A`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_MINUS`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ZACCEL_BIT6`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ZACCEL_BIT7`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_HOME`](wiiuse-wiiuse.md#other-constants), [`WIIMOTE_BUTTON_ALL`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_FULL_R`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_PLUS`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_HOME`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_MINUS`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_FULL_L`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_DOWN`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_RIGHT`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_UP`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_LEFT`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_ZR`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_X`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_A`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_Y`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_B`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_ZL`](wiiuse-wiiuse.md#other-constants), [`CLASSIC_CTRL_BUTTON_ALL`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_PLUS`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_MINUS`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_STRUM_DOWN`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_STRUM_UP`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_YELLOW`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_GREEN`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_BLUE`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_RED`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_ORANGE`](wiiuse-wiiuse.md#other-constants), [`GUITAR_HERO_3_BUTTON_ALL`](wiiuse-wiiuse.md#other-constants), [`cmd_blk_s`](wiiuse-wiiuse.md#cmd_blk_s), [`classic_ctrl_t`](wiiuse-wiiuse.md#classic_ctrl_t), [`guitar_hero_3_t`](wiiuse-wiiuse.md#guitar_hero_3_t), [`wiimote_state_t`](wiiuse-wiiuse.md#wiimote_state_t), [`wiimote`](wiiuse-wiiuse.md#wiimote), [`wiimote_listen`](wiiuse-wiiuse.md#wiimote_listen), [`wiiuse_connect()`](wiiuse-wiiuse.md#wiiuse_connect)

**Not in libogc2:** `WII_U_PRO_CTRL_BUTTON_RSTICK`, `WII_U_PRO_CTRL_BUTTON_LSTICK`, `WII_U_PRO_CTRL_BUTTON_EXTRA`, `WII_U_PRO_CTRL_BUTTON_ALL`, `WII_U_PRO_CTRL_CHARGING`, `WII_U_PRO_CTRL_WIRED`, `WII_U_PRO_CTRL_BATTERY`, `CLASSIC_TYPE_ORIG`, `CLASSIC_TYPE_PRO`, `CLASSIC_TYPE_WIIU`, `wiiuse_accept()`

## wiiuse/wpad.h

**New:** [`WPAD_ControlLed()`](wiiuse-wpad.md#wpad_controlled)

**New constants:** `WPAD_LED_NONE`, `WPAD_LED_1`, `WPAD_LED_2`, `WPAD_LED_3`, `WPAD_LED_4`

**Changed:** [`WPAD_BUTTON_LEFT`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_RIGHT`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_DOWN`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_UP`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_PLUS`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_2`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_1`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_B`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_A`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_MINUS`](wiiuse-wpad.md#other-constants), [`WPAD_BUTTON_HOME`](wiiuse-wpad.md#other-constants), [`WPAD_NUNCHUK_BUTTON_Z`](wiiuse-wpad.md#other-constants), [`WPAD_NUNCHUK_BUTTON_C`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_FULL_R`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_PLUS`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_HOME`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_MINUS`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_FULL_L`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_DOWN`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_RIGHT`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_UP`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_LEFT`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_ZR`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_X`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_A`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_Y`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_B`](wiiuse-wpad.md#other-constants), [`WPAD_CLASSIC_BUTTON_ZL`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_PLUS`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_MINUS`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_STRUM_DOWN`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_STRUM_UP`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_YELLOW`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_GREEN`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_BLUE`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_RED`](wiiuse-wpad.md#other-constants), [`WPAD_GUITAR_HERO_3_BUTTON_ORANGE`](wiiuse-wpad.md#other-constants), [`WPAD_Shutdown()`](wiiuse-wpad.md#wpad_shutdown)

**Not in libogc2:** `WPAD_MAX_WIIMOTES`, `WPAD_WII_U_PRO_BUTTON_RSTICK`, `WPAD_WII_U_PRO_BUTTON_LSTICK`, `WPAD_DISCON_AUTH_FAILURE`, `WPAD_DISCON_TIMEOUT`, `WPAD_DISCON_SYNC_PRESSED`, `WPAD_DISCON_BATTERY_DIED`, `WPAD_DISCON_POWER_OFF`, `WPAD_DISCON_IDLE_TIMEOUT`, `WPAD_DISCON_REPEATED_ATTEMPTS`, `WPADDisconnectCallback`, `WPADStatusCallback`, `WPADHostSyncBtnCallback`, `WPAD_Search()`, `WPAD_StopSearch()`, `WPAD_StartPairing()`, `WPAD_WipeSavedControllers()`, `WPAD_SetDisconnectCallback()`, `WPAD_SetHostSyncButtonCallback()`, `WPAD_SetStatusCallback()`, `WPAD_PadStatus()`, `WPAD_IsBatteryCritical()`
