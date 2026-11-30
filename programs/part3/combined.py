"""Combine the independent necessary constraints with the audited switch coset CNF."""
import os
from pysat.formula import CNF
from pathlib import Path
from subprocess import run
import sys
base=CNF(from_file='cnf/K_3_3_3_le14_sym_cadical.cnf')
extra=CNF(from_file='necessary.cnf')
shift=base.nv
for row in extra:
    base.append([lit if abs(lit)<=216 else (1 if lit>0 else -1)*(shift+abs(lit)) for lit in row])
base.to_file('combined.cnf')
result=run(['kissat','-q','--time='+os.environ.get('SAT_SECONDS','500'),'combined.cnf'],capture_output=True,text=True,timeout=540)
print(result.returncode,result.stdout.splitlines()[:1])
