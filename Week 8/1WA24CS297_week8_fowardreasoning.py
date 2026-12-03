
# Knowledge Base using First Order Logic
# Proving a query using Forward Chaining

# Initial facts
facts = {
    ("Parent", "John", "Mary"),
    ("Parent", "Mary", "Sam"),
    ("Parent", "Sam", "Alex")
}

# Rule:
# If X is a parent of Y and Y is a parent of Z,
# then X is a grandparent of Z.

def forward_chaining(facts):
    new_facts = set(facts)

    while True:
        added = False

        for fact1 in list(new_facts):
            for fact2 in list(new_facts):

                # Apply the Grandparent rule
                if (fact1[0] == "Parent" and
                    fact2[0] == "Parent" and
                    fact1[2] == fact2[1]):

                    conclusion = (
                        "Grandparent",
                        fact1[1],
                        fact2[2]
                    )

                    if conclusion not in new_facts:
                        new_facts.add(conclusion)
                        added = True
                        print("Derived:", conclusion)

        if not added:
            break

    return new_facts


# Display initial knowledge base
print("Initial Knowledge Base:")
for fact in sorted(facts):
    print(fact)

# Perform forward chaining
print("\nForward Reasoning:")
result = forward_chaining(facts)

# Given query
query = ("Grandparent", "John", "Sam")

print("\nQuery:", query)

if query in result:
    print("Query is PROVED using Forward Chaining.")
else:
    print("Query cannot be proved.")
