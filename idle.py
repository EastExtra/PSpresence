import ctypes 
from pathlib import Path


_lib = ctypes.CDLL(str(Path(__file__).parent / "native" / "libpsidle.dylib"))
_lib.ps_idle_seconds.argtypes = []
_lib.ps_idle_seconds.restype = ctypes.c_double  

def idle_seconds():
    return _lib.ps_idle_seconds()

    
