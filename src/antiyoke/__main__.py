'''Allow AntiYoke to be run as a standalone application python -m antiyoke'''

from antiyoke.application import main

if __name__ == '__main__':
    raise SystemExit(main())