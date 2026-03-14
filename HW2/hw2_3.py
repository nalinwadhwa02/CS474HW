from z3 import *

x, y = Reals('x y')

psi = ForAll(x, Exists(y, And(2*y > 3*x, 4*y < 8*x + 10)))

goal = Goal()
goal.add(psi)
tactic = Tactic('qe')
result = tactic(goal)
print("QE result:", result)

# psi should be unsat (False as a sentence)
s1 = Solver()
s1.add(psi)
print("psi is:", s1.check())
