from retriever import retrieve_debug_solution

print("\n" + "=" * 80)
print("AI DEBUG RETRIEVAL SYSTEM")
print("=" * 80)

while True:

    # User query
    query = input("\nEnter Debug Issue (or type exit): ")

    if query.lower() == "exit":
        break

    # Retrieve matching debug solutions
    results = retrieve_debug_solution(query)

    print("\n" + "=" * 80)
    print("TOP MATCHING DEBUG RESULTS")
    print("=" * 80)

    for i, result in enumerate(results):

        print(f"\nResult {i+1}")

        print("\nIssue:")
        print(result["issue"])

        print("\nRoot Cause:")
        print(result["root_cause"])

        print("\nSuggested Solution:")
        print(result["solution"])

        print("\nSimilarity Score:")
        print(result["similarity_score"])

        print("-" * 80)