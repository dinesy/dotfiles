from pipetools import pipe
from pipetools import X
from pipetools import foreach
from pipetools import foreach_do
from pipetools import as_args
from pipetools import count
from pipetools import debug_print
from pipetools import drop_first
from pipetools import take_first
from pipetools import select_first
from pipetools import take_until
from pipetools import take_until_including
from pipetools import flatten
from pipetools import group_by
from pipetools import sort_by
from pipetools import tee
from pipetools import unless
from pipetools import where
from pipetools import where_not
from pipetools import maybe
from pipetools import xpartial
import numpy as np
import pandas as pd


def mdict(input, delim=r"\n", sep="="):
    return {k: v for item in re.split(delim, input) for k, v in [item.split(sep, 1)]}
    # for item in re.split(delim, input):
    #     g = item.split(split)
    #     print(g)
    #     k, v = g


# mdict = xpartial(_mdict)

n = int(x)
s = x.split()
d = x.split(".")
sl = x.split("/")
cma = re.split(r",\s*", x)
cln = x.split(":")
scl = x.split(";")
# ach = re.split(r'[./:;')

j = json.load(stdin)
y = yaml.load(stdin)
icsv = pd.read_csv(stdin)

sq = "'"
dq = '"'
