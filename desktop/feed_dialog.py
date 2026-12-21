"""Explicit signed feed import. GPL-3.0-only."""
from tkinter import filedialog, messagebox, simpledialog
from shared.bundles import MANIFEST_LIMIT, PAYLOAD_LIMIT
from shared.feeds import bounded_bytes
from shared.scanner import SkipFile


def status_text(tr,feed):
    if feed is None:
        return tr("feed_unconfigured")
    state=feed.status()
    if state=="invalid":
        return tr("feed_invalid")
    return tr("feed_"+state).format(sequence=feed.info["sequence"],count=len(feed.hashes),
                                    expiry=feed.info["expires_utc"],pin=feed.info["key_sha256"][:12])


def choose_import(parent,tr,store):
    """Select and confirm locally; returns args or None; writes nothing."""
    def choose(key):
        return filedialog.askopenfilename(parent=parent,title=tr(key))
    initial=not store.exists()
    kwargs={}
    if initial:
        if not messagebox.askyesno(tr("feed_title"),tr("feed_pin_warning"),parent=parent):
            return None
        key=choose("feed_choose_key")
        if not key:
            return None
        pin=simpledialog.askstring(tr("feed_title"),tr("feed_pin"),parent=parent)
        if pin is None:
            return None
        floor=simpledialog.askinteger(tr("feed_title"),tr("feed_floor"),minvalue=1,maxvalue=2**53-1,parent=parent)
        if floor is None:
            return None
        kwargs=dict(key=key,pin=pin.strip().lower(),floor=floor)
    paths=[]
    for field in ("feed_choose_manifest","feed_choose_signature","feed_choose_payload"):
        path=choose(field)
        if not path:
            return None
        paths.append(path)
    if not messagebox.askyesno(tr("feed_title"),tr("feed_confirm"),parent=parent):
        return None
    return paths,kwargs


def import_selected(store,choice):
    paths,kwargs=choice
    kwargs=dict(kwargs)
    if "key" in kwargs:
        kwargs["key"]=bounded_bytes(kwargs["key"],32)
    return store.install(*(bounded_bytes(path,limit) for path,limit in zip(paths,(MANIFEST_LIMIT,64,PAYLOAD_LIMIT))),**kwargs)
