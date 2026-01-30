import importlib
import sys
try:
    m = importlib.import_module('modelos.vehiculo')
    print('module loaded:', m)
    print('attrs:', [a for a in dir(m) if not a.startswith('__')])
except Exception as e:
    print('ERROR:', type(e).__name__, e)
    sys.exit(1)
