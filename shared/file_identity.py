"""Consistent path/handle identity on Windows; fail closed if metadata is unavailable.

Do not compare the Windows CRT fstat inode with os.lstat's file index. Use
FileIdInfo (volume serial plus 128-bit file ID), FileBasicInfo and
FileStandardInfo for both observations. POSIX keeps native lstat/fstat.
No volume locking or guarantee against a hostile local filesystem.
"""
from __future__ import annotations
from dataclasses import dataclass
from functools import lru_cache
import os
from pathlib import Path
import stat

@dataclass(frozen=True)
class WindowsStat:
    st_dev: int
    st_ino: int
    st_size: int
    st_mtime_ns: int
    st_ctime_ns: int
    st_mode: int
    st_file_attributes: int
    st_nlink: int

@lru_cache(maxsize=1)
def _windows_api():
    import ctypes as c
    from ctypes import wintypes as w
    class Id(c.Structure):
        _fields_=[("volume",c.c_uint64),("id",c.c_ubyte*16)]
    class Basic(c.Structure):
        _fields_=[("created",c.c_int64),("access",c.c_int64),("write",c.c_int64),
                  ("change",c.c_int64),("attrs",c.c_uint32)]
    class Standard(c.Structure):
        _fields_=[("allocated",c.c_int64),("size",c.c_int64),("links",c.c_uint32),
                  ("delete_pending",c.c_ubyte),("directory",c.c_ubyte)]
    k=c.WinDLL("kernel32",use_last_error=True)
    k.CreateFileW.argtypes=[w.LPCWSTR,w.DWORD,w.DWORD,c.c_void_p,w.DWORD,w.DWORD,w.HANDLE]
    k.CreateFileW.restype=w.HANDLE
    k.GetFileInformationByHandleEx.argtypes=[w.HANDLE,c.c_int,c.c_void_p,w.DWORD]
    k.GetFileInformationByHandleEx.restype=w.BOOL
    k.GetFileType.argtypes=[w.HANDLE];k.GetFileType.restype=w.DWORD
    k.CloseHandle.argtypes=[w.HANDLE];k.CloseHandle.restype=w.BOOL
    return c,k,Id,Basic,Standard

def _handle_stat(handle):
    c,k,Id,Basic,Standard=_windows_api()
    if k.GetFileType(handle)!=1: # FILE_TYPE_DISK only
        raise OSError("unsupported_file_type")
    ident,basic,standard=Id(),Basic(),Standard()
    for klass,obj in ((18,ident),(0,basic),(1,standard)):
        if not k.GetFileInformationByHandleEx(handle,klass,c.byref(obj),c.sizeof(obj)):
            raise c.WinError(c.get_last_error())
    inode=int.from_bytes(bytes(ident.id),"little")
    if not inode or not basic.write or not basic.change or standard.delete_pending or standard.size<0:
        raise OSError("unsupported_file_identity")
    mode=stat.S_IFDIR if standard.directory else stat.S_IFREG
    epoch=116444736000000000 # 100 ns units between Windows and Unix epochs
    return WindowsStat(ident.volume,inode,standard.size,(basic.write-epoch)*100,
                       (basic.change-epoch)*100,mode,basic.attrs,standard.links)

def path_stat(path):
    if os.name!="nt":
        return Path(path).lstat()
    c,k,*_=_windows_api()
    # Read attributes, not contents. OPEN_REPARSE_POINT avoids following final
    # junctions/symlinks; BACKUP_SEMANTICS permits querying directory identity.
    handle=k.CreateFileW(os.fspath(path),0x80,0x7,None,3,0x02200000,None)
    if handle is None or handle==c.c_void_p(-1).value:
        raise c.WinError(c.get_last_error())
    try:return _handle_stat(handle)
    finally:k.CloseHandle(handle)

def descriptor_stat(fd):
    if os.name!="nt":
        return os.fstat(fd)
    import msvcrt
    return _handle_stat(msvcrt.get_osfhandle(fd))
