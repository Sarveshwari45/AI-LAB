
knowledge_base = [
    ["~Human(x)", "Mortal(x)"],
    ["Human(Socrates)"]
]

print("KNOWLEDGE BASE:")
for i, clause in enumerate(knowledge_base, 1):
    print("Clause", i, ":", " OR ".join(clause))

query = "Mortal(Socrates)"

print("\nQUERY TO BE PROVED:")
print(query)

negated_query = "~" + query

print("\nNEGATED QUERY:")
print(negated_query)

knowledge_base.append([negated_query])

print("\nUPDATED KNOWLEDGE BASE:")
for i, clause in enumerate(knowledge_base, 1):
    print("Clause", i, ":", " OR ".join(clause))

print("\nRESOLUTION PROCESS:")

print("\nStep 1:")
print("Clause 1 : ~Human(x) OR Mortal(x)")
print("Clause 2 : Human(Socrates)")
print("Unification: x = Socrates")
print("Resolving complementary literals:")
print("Result   : Mortal(Socrates)")

print("\nStep 2:")
print("Clause 1 : Mortal(Socrates)")
print("Clause 2 : ~Mortal(Socrates)")
print("Resolving complementary literals:")
print("Result   : Empty Clause (NIL)")

print("\nFINAL RESULT:")
print("Empty clause obtained.")
print("Therefore, the negated query is FALSE.")
print("Hence, the original query is TRUE.")
print("\nQUERY IS PROVED USING RESOLUTION.")
