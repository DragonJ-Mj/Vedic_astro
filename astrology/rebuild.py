"""Lets any generated block (Insight / Section / Item) be regenerated in another language later
(used by Notes and Export so a note saved in English can be exported in Hindi)."""
from __future__ import annotations

import functools


def rebuildable(fn):
    @functools.wraps(fn)
    def wrapper(*a, **k):
        res = fn(*a, **k)
        if isinstance(res, list):
            for i, obj in enumerate(res):
                try:
                    obj.rebuild = (lambda i=i: fn(*a, **k)[i])
                except AttributeError:
                    pass
        else:
            try:
                res.rebuild = lambda: fn(*a, **k)
            except AttributeError:
                pass
        return res
    return wrapper
