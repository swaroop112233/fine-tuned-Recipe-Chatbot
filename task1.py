from rapidfuzz import process, fuzz


names = [
    "Geetha", "Geeta", "Gita", "Gitu", "Geethu", "Githa", "Gitta", "Gituu", "Geethu","Geetanjali"
    "Seetha", "Seeta", "Sita", "Sheetha", "Sheeta", "Sitha", "Sitah", "Seetah", "Seeta",
    "Jyothi", "Jyoti", "Jothi", "Joti", "Joythi", "Jyohti",
    "Swaroop", "Swarup", "Swaroup", "Swarop", "Swarupu", "Swaruup","Swaroopa",
    "Anjali", "Anjaly", "Anjalee", "Anjli", "Anjaali", "Aanjali",
    "Madhu", "Maadhu", "Madhuu", "Maadu", "Madhoo", "Maddu", "Madhumitha"
]

user_input = input("name: ").lower()

names_lower = [n.lower() for n in names]
matches = process.extract(user_input, names_lower, scorer=fuzz.ratio, limit=4)

print("\nClosest Match:")
best_name = names[matches[0][2]]
print(best_name, "Score:", matches[0][1])

print("\nSimilar names:")
for name_lower, score, idx in matches:
    print(names[idx], "-", score)
