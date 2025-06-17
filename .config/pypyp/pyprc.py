from pipetools import (
    pipe,
    X,
    foreach,
    foreach_do,
    as_args,
    count,
    debug_print,
    drop_first,
    take_first,
    select_first,
    take_until,
    take_until_including,
    flatten,
    group_by,
    sort_by,
    tee,
    unless,
    where,
    where_not,
    maybe,
    xpartial,
)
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
