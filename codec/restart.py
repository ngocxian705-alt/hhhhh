# @KiraDevX
# @zox_z7
# @YO4RU

import os

# @KiraDevX | @zox_z7 | @YO4RU
def ResTarT_BoT():
    # @KiraDevX | @zox_z7 | @YO4RU
    print('\nError In Src! ')
    p = psutil.Process(os.getpid())
    open_files = p.open_files()
    connections = p.net_connections()
    for handler in open_files:
        try:
            os.close(handler.fd)
        except Exception:
            pass           
    for conn in connections:
        try:
            conn.close()
        except Exception:
            pass
    sys.path.append(os.path.dirname(os.path.abspath(sys.argv[0])))
    python = sys.executable
    os.execl(python, python, *sys.argv)

# @KiraDevX | @zox_z7 | @YO4RU
