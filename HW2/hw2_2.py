from z3 import *


# Problem 2(a) - Quantifier Elimination
def problem2a():
    l1, u1, l2, u2, z, w = Reals('l1 u1 l2 u2 z w')

    inner = Exists(w, And(l1 < w, w < u1, l2 < w, w < u2, w != z))

    antecedent = And(l1 < z, z < u1, l2 < z, z < u2)
    phi = ForAll(z, Implies(antecedent, inner))

    goal = Goal()
    goal.add(phi)
    tactic = Tactic('qe')
    result = tactic(goal)
    print("QE result:", result)

    s = Solver()
    s.add(Not(phi))
    check = s.check()
    print("Not(phi) is:", check)


# Problem 2(b) - Interval Graphs

def problem2b():
    # Interval endpoints for each vertex in G
    l1, u1 = Reals('l1 u1')
    l2, u2 = Reals('l2 u2')
    l3, u3 = Reals('l3 u3')
    l4, u4 = Reals('l4 u4')

    # Well-formedness constraint
    well_formed = And(l1 < u1, l2 < u2, l3 < u3, l4 < u4)

    # Edges constraint in G
    # (v1, v2), (v1, v3), (v2, v4), (v3, v4)
    edges = And(
        And(l1 < u2, l2 < u1), 
        And(l1 < u3, l3 < u1),
        And(l2 < u4, l4 < u2),
        And(l3 < u4, l4 < u3), 
    )

    # Non-edges should not intersect
    # (v1, v4), (v2, v3)
    non_edges = And(
        Not(And(l1 < u4, l4 < u1)), 
        Not(And(l2 < u3, l3 < u2)),
    )

    # alpha_G
    alpha_G = Exists(
        [l1, u1, l2, u2, l3, u3, l4, u4],
        And(well_formed, edges, non_edges)
    )

    s = Solver()
    s.add(alpha_G)
    check = s.check()
    print("alpha_G is:", check)

if __name__ == "__main__":
    problem2a()
    problem2b()
