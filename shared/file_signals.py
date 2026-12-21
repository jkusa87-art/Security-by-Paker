"""Bounded file-header/name signals, not malware verdicts. No executing or parsing archives."""
from __future__ import annotations
import re

HEADER_LIMIT=64*1024
DOCUMENT_EXTS=frozenset({
    ".pdf",".doc",".docx",".xls",".xlsx",".ppt",".pptx",".odt",".ods",".rtf",".txt",
    ".jpg",".jpeg",".png",".gif",".webp",".bmp",".svg",".mp3",".wav",".mp4",".mov",
    ".avi",".mkv",".zip",".rar",".7z",".csv",".heic",".tif",".tiff",".webm",".epub",".odg",".flac",".m4a",
})
ACTIVE_EXTS=frozenset({
    ".exe",".scr",".com",".bat",".cmd",".ps1",".vbs",".vbe",".js",".jse",".wsf",
    ".wsh",".hta",".msi",".msp",".lnk",".url",".cpl",".pif",".reg",
    ".appref-ms",".application",".chm",".msc",".sct",".vhd",".vhdx",".iso",".img",".psm1",".psd1",".jar",
})
# Direction-changing controls used to misrepresent the display of file names.
BIDI=frozenset("\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")


def pe_like(header):
    """Minimum coherent PE signature and optional header; not a valid-PE verdict."""
    if len(header)<64 or header[:2]!=b"MZ":
        return False
    offset=int.from_bytes(header[60:64],"little")
    if offset<64 or offset+26>len(header) or header[offset:offset+4]!=b"PE\0\0":
        return False
    sections=int.from_bytes(header[offset+6:offset+8],"little")
    optional_size=int.from_bytes(header[offset+20:offset+22],"little")
    if not 1<=sections<=96 or optional_size<2 or offset+24+optional_size+40*sections>len(header):
        return False
    magic=header[offset+24:offset+26]
    return (magic==b"\x0b\x01" and optional_size>=96) or (magic==b"\x0b\x02" and optional_size>=112)


def elf_like(header):
    """Minimum coherent ELF identification and header size only."""
    if len(header)<16 or header[:4]!=b"\x7fELF" or header[4] not in (1,2) or header[5] not in (1,2) or header[6]!=1:
        return False
    kind=header[4]
    endian="little" if header[5]==1 else "big"
    size,off=(52,40) if kind==1 else (64,52)
    if len(header)<size:
        return False
    # ET_EXEC, ET_DYN; other ELF objects not considered executable-like here.
    return (int.from_bytes(header[16:18],endian) in (2,3)
            and int.from_bytes(header[18:20],endian)!=0
            and int.from_bytes(header[20:24],endian)==1
            and int.from_bytes(header[off:off+2],endian)==size)


# Restricted set: avoid flagging normal emoji ZWJ or language joiners.
INVISIBLE=frozenset("\u200b\u2060\ufeff\u00ad")
# These formats are not normally ZIP containers (unlike Office OOXML, ODF, EPUB).
NON_ZIP_EXTS=frozenset({".pdf",".png",".jpg",".jpeg",".gif",".webp",".bmp",".heic",".tif",".tiff",
                        ".wav",".mp3",".flac",".m4a",".mp4",".mov",".avi",".mkv",".webm",".rtf",".txt"})
SHORTCUT_PREFIX=bytes.fromhex("4c0000000114020000000000c000000000000046")
SCRIPT_INTERPRETERS=frozenset({"sh","bash","dash","zsh","ksh","fish","python","python2","python3","perl","ruby","node","php","pwsh","powershell"})

def shell_link_like(header):
    return len(header)>=76 and header.startswith(SHORTCUT_PREFIX)

def internet_shortcut_like(header):
    sample=header[:4096]
    try:
        if sample.startswith((b"\xff\xfe",b"\xfe\xff")):
            text=sample.decode("utf-16",errors="strict")
        else:
            text=sample.decode("utf-8-sig",errors="strict")
    except UnicodeError:
        return False
    rows=text.splitlines()
    return bool(rows and rows[0].strip().casefold()=="[internetshortcut]"
                and any(re.match(r"(?i)^\s*url\s*=\s*\S",r) for r in rows[1:]))

def script_like(header):
    # Only a short first line and a known interpreter token, without execution.
    line=header[:256].split(b"\n",1)[0].rstrip(b"\r")
    if not line.startswith(b"#!") or len(line)>=256:
        return False
    try: parts=line[2:].decode("ascii").split()
    except UnicodeError: return False
    if not parts or not parts[0].startswith("/"):
        return False
    command=parts[0].rsplit("/",1)[-1]
    if command=="env":
        if len(parts)<2:return False
        command=parts[1] if parts[1]!="-S" else parts[2] if len(parts)>2 else ""
    return command in SCRIPT_INTERPRETERS

def zip_header_like(header):
    # A local-file or empty central-directory signature and fixed header only.
    if len(header)>=30 and header.startswith(b"PK\x03\x04"):
        version=int.from_bytes(header[4:6],"little")
        name_len=int.from_bytes(header[26:28],"little")
        extra_len=int.from_bytes(header[28:30],"little")
        return 10<=version<=63 and name_len>0 and 30+name_len+extra_len<=len(header)
    return (len(header)>=22 and header.startswith(b"PK\x05\x06")
            and header[4:20]==b"\0"*16 and 22+int.from_bytes(header[20:22],"little")<=len(header))

def inspect_name_header(name,header):
    # Only basename supplied by scanner, not a filepath or user-selected URI.
    header=header[:HEADER_LIMIT]
    # Windows commonly treats final spaces/dots specially. Report the visible
    # misleading suffix, without relying on filename normalization for identity.
    short=name.rstrip(" .")
    names=short.casefold().split(".")
    suffix="."+names[-1] if len(names)>1 else ""
    signals=[]
    if any(c in BIDI for c in name):
        signals.append(("bidi_filename","directional_control"))
    if any(c in INVISIBLE for c in name) and suffix in DOCUMENT_EXTS|ACTIVE_EXTS:
        signals.append(("invisible_filename","invisible_control"))
    if len(names)>=3 and names[0] and "."+names[-2] in DOCUMENT_EXTS and suffix in ACTIVE_EXTS:
        signals.append(("double_extension","document_then_active"))
    elif len(names)>=3 and names[0] and "."+names[-2].rstrip(" ") in DOCUMENT_EXTS and suffix in ACTIVE_EXTS:
        signals.append(("padded_extension","document_space_then_active"))
    if short!=name and suffix in ACTIVE_EXTS:
        signals.append(("trailing_extension","active_suffix_trailing_space_or_dot"))
    # Fullwidth full stop can visually suggest a dot, not necessarily a real
    # extension. Never use the normalized value to open or rename files.
    if "\uff0e" in short:
        visual=short.replace("\uff0e",".").casefold().split(".")
        if len(visual)>=3 and "."+visual[-2] in DOCUMENT_EXTS and "."+visual[-1] in ACTIVE_EXTS:
            signals.append(("lookalike_extension","fullwidth_dot"))
    if suffix in DOCUMENT_EXTS:
        if pe_like(header):
            signals.append(("executable_disguised","PE-like"))
        elif elf_like(header):
            signals.append(("executable_disguised","ELF-like"))
        elif shell_link_like(header):
            signals.append(("shortcut_disguised","LNK-like"))
        elif internet_shortcut_like(header):
            signals.append(("shortcut_disguised","URL-like"))
        elif script_like(header):
            signals.append(("script_disguised","shebang"))
        elif suffix in NON_ZIP_EXTS and zip_header_like(header):
            signals.append(("archive_disguised","ZIP-like"))
    return signals
