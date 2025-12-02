from typing import Any, Optional, Protocol

"""
Facade for the fictionalpersister backend exposing only load and save.
Place this file at /Volumes/External/Dropbox/Projects/coding practice/mocks/src/our_persister.py
"""



class _PersisterLike(Protocol):
    def load(self, key: str) -> Any:
        ...
    def save(self, key: str, value: Any) -> None:
        ...

class KeyNotFoundError(Exception):
    """Raised when a requested key is not found in the persister."""
    pass

class SaveException(Exception):
    """Raised when saving a key, value fails."""
    pass

class OurPersister:
    """
    Simple facade around a fictional persister implementation that exposes
    only load and save methods.

    Usage:
        p = OurPersister()  # will try to import fictionalpersister.FictionalPersister
        value = p.load("some_key")
        p.save("some_key", value)
    Or inject a backend implementing load/save:
        p = OurPersister(backend=my_backend)
    """

    def __init__(self, backend: Optional[_PersisterLike] = None) -> None:
        if backend is None:
            try:
                from fictionalpersister import FictionalPersister  # type: ignore
            except Exception as exc:
                raise RuntimeError(
                    "No backend provided and fictionalpersister couldn't be imported"
                ) from exc
            backend = FictionalPersister()
        self._backend: _PersisterLike = backend

    def load(self, key: str) -> Any:
        """Load a value by key from the underlying persister."""
        try:
            value = self._backend.load(key)
        except KeyError:
            raise KeyNotFoundError(f"Key '{key}' not found in persister.")
        return value

    def save(self, key: str, value: Any) -> None:
        """Save a value by key to the underlying persister."""
        if not self._backend.save(key, value):
            raise SaveException("Unable to save '{value}' at '{key}'")
        return True
        