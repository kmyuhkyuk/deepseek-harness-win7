import os
import builtins

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

_orig_import = builtins.__import__
_SKIP_CALLERS = {"PIL._typing", "datalore.display.supported_data_type"}

def _guard_numpy_import(name, globals=None, locals=None, fromlist=(), level=0):
    if (name == "numpy" or name.startswith("numpy.")) and globals:
        if globals.get("__name__") in _SKIP_CALLERS:
            raise ImportError(f"Skip {name} in {globals.get('__name__')} to save memory")
    return _orig_import(name, globals, locals, fromlist, level)

builtins.__import__ = _guard_numpy_import
