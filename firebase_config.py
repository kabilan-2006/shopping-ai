import os
import firebase_admin
from firebase_admin import credentials, firestore

_APP = None
_DB = None


def _key_path():
    return os.getenv("FIREBASE_KEY_PATH", "firebase-key.json")


def firebase_is_configured():
    path = _key_path()
    return os.path.isfile(path) and os.path.getsize(path) > 0


def get_firestore_client():
    global _APP, _DB

    if _DB is not None:
        return _DB

    if not firebase_is_configured():
        raise RuntimeError("firebase-key.json is missing or empty.")

    if not firebase_admin._apps:
        cred = credentials.Certificate(_key_path())
        _APP = firebase_admin.initialize_app(cred)
    else:
        _APP = firebase_admin.get_app()

    _DB = firestore.client()
    return _DB
