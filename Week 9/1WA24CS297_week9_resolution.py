
# First Order Logic Resolution using Python

def unify(x, y, subst):
    if x == y:
        return subst

    if x.startswith("?"):
        subst[x] = y
        return subst

    if y.startswith("?"):
        subst[y] = x
        return subst

    return None


def substitute(term, subst):
    while term in subst:
        term = subst[term]
    return term


def resolve(c1, c2):
    resolvents = []

    for i, (pred1, args1, neg1) in enumerate(c1):
        for j, (pred2, args2, neg2) in enumerate(c2):

            if pred1 != pred2 or neg1 == neg2:
                continue

            subst = {}
            valid = True

            for a, b in zip(args1, args2):
                subst = unify(
                    substitute(a, subst),
                    substitute(b, subst),
                    subst
                )

                if subst is None:
                    valid = False
                    break

            if valid:
                new_clause = []

                for k, literal in enumerate(c1):
                    if k != i:
                        p, args, neg = literal
                        new_clause.append(
                            (p, tuple(substitute(a, subst)
                                      for a in args), neg)
                        )

                for k, literal in enumerate(c2):
                    if k != j:
                        p, args, neg = literal
                        new_clause.append(
                            (p, tuple(substitute(a, subst)
                                      for a in args), neg)
                        )

                # Remove duplicate literals
                new_clause = list(set(new_clause))
                resolvents.append(frozenset(new_clause))

    return resolvents


def resolution(kb):
    clauses = set(frozenset(c) for c in kb)

    while True:
        new_clauses = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                resolvents = resolve(
                    clause_list[i], clause_list[j]
                )

                for clause in resolvents:
                    if len(clause) == 0:
                        return True

                    new_clauses.add(clause)

        if new_clauses.issubset(clauses):
            return False

        clauses.update(new_clauses)


# Knowledge Base:
# All humans are mortal.
# Socrates is a human.
#
# Query: Socrates is mortal.

# Clause 1: NOT Human(x) OR Mortal(x)
# Clause 2: Human(Socrates)

knowledge_base = [
    [
        ("Human", ("?x",), True),
        ("Mortal", ("?x",), False)
    ],
    [
        ("Human", ("Socrates",), False)
    ]
]

# Negation of query: NOT Mortal(Socrates)
knowledge_base.append([
    ("Mortal", ("Socrates",), True)
])

print("Knowledge Base:")
print("1. All humans are mortal.")
print("2. Socrates is a human.")

print("\nQuery: Mortal(Socrates)")
print("Negated query added to the knowledge base.")

print("\nApplying Resolution...")

if resolution(knowledge_base):
    print("Empty clause obtained.")
    print("Query is PROVED using Resolution.")
else:
    print("Empty clause not obtained.")
    print("Query could not be proved.")
