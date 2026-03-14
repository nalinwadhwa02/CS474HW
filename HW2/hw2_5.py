from z3 import *

p, q, r = Bools('p q r')

C1 = Or(q, Not(r))
C2 = Or(Not(p), r)
C3 = Or(Not(q), r, p)
C4 = Or(p, q, Not(q))  # tautology
C5 = Or(Not(r), q)

phi = And(C1, C2, C3, C4, C5)

C6 = Or(q, Not(p))       # derived: C1 + C2 on r
C7 = Or(r, Not(q))       # derived: C2 + C3 on p

psi = And(C1, C2, C3, C5, C6, C7)

s1 = Solver()
s1.add(phi)
check1 = s1.check()
print("phi is:", check1)

s2 = Solver()
s2.add(Not(phi == psi))
check2 = s2.check()
print("Not(phi <=> psi) is:", check2)
