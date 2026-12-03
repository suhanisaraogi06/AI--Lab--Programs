def implies(p, q):
    return not p or q


def check_entailment(kb, query):
    for p in [True, False]:
        for q in [True, False]:
            for r in [True, False]:

                model = {'P': p, 'Q': q, 'R': r}

                kb_true = kb(model)
                query_true = query(model)

                if kb_true and not query_true:
                    return False

    return True


# Knowledge Base
def knowledge_base(m):
    P = m['P']
    Q = m['Q']
    R = m['R']

    return implies(P, Q) and implies(Q, R) and P


# Query: R
def query(m):
    return m['R']


print("Knowledge Base:")
print("1. P -> Q")
print("2. Q -> R")
print("3. P")

print("\nQuery: R")

if check_entailment(knowledge_base, query):
    print("\nThe Knowledge Base entails the query.")
else:
    print("\nThe Knowledge Base does not entail the query.")