"""python -m replaygate.benchmark: the same command as `python -m replaygate benchmark`."""
import argparse

from .main import __doc__ as description
from .main import add_arguments, run

if __name__ == "__main__":
    p = argparse.ArgumentParser(prog="python -m replaygate.benchmark", description=description,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    add_arguments(p)
    run(p.parse_args())
