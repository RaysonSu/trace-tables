import resource as _resource
from random import *

_MEMORY_LIMIT = 0x10000000000 # 64kb
_CPU_TIME_LIMIT = 1  # 1sec
_WRITE_LIMIT = 0x10000 # 64kB

_LOG_FILE = "tmp/log.out"

# class List(UserList):
#     def __init__(self, iter = None, super_secret_name = None):
#         for

class _Var:
    file = open(_LOG_FILE, "w")

    def __init__(self, name):
        self.__data = None
        self.__name = name

    @property
    def name(self):
        return self.__name

    @property
    def data(self):
        return self.__data
    
    @data.setter
    def data(self, x):
        if isinstance(x, _Var):
            self.__data = x.data
        else:
            _print(f"variable assigned: {self.__name} = {repr(x)}", file=_Var.file)
            self.__data = x
    
    def set_data(self, x):
        self.data = x
        return x
    
    def force_set_data(self, x):
        self.__data = x
    
    def __repr__(self):
        return repr(self.__data)

    def __hash__(self):
        return hash(self.__data)

def _get_args_dict(fn, args, kwargs):
    args_names = fn.__code__.co_varnames[:fn.__code__.co_argcount]
    return {**dict(zip(args_names, args)), **kwargs}

def _logger(f):
    def logged(*args, **kwargs):
        fixed_args = _get_args_dict(f, args, kwargs)
        new_kwargs = {k: _Var(k) for k in fixed_args}
        for k, v in fixed_args.items():
            new_kwargs[k].force_set_data(v)

        sig = f"{f.__name__}("
        sig += ", ".join((f"{k} = {v}" for k, v in new_kwargs.items()))
        sig += f")"
        _print("function call:", sig)
        
        ret = f(**new_kwargs)

        _print("function return:", sig, "=", repr(ret))
        return ret
    
    var = _Var({f.__name__})
    var.force_set_data(logged)
    return var

__output = _Var("OUTPUT")
# del open

_print = print
def print(*args) -> None:
    __output.data = " ".join(map(str, args))

def _set_mem_limit():
    # virtual memory
    _resource.setrlimit(_resource.RLIMIT_AS, (_MEMORY_LIMIT, _MEMORY_LIMIT))
    # cpu time
    _resource.setrlimit(_resource.RLIMIT_CPU, (_CPU_TIME_LIMIT, _CPU_TIME_LIMIT))
    # write limit i.e. don't allow an infinite stream to stdout/stderr
    _resource.setrlimit(_resource.RLIMIT_FSIZE, (_WRITE_LIMIT, _WRITE_LIMIT))
a = _Var('a')
a.data = 10