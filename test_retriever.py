from retriever.retriever import Retriever

retriever = Retriever()

results = retriever.search(
    "UPS requirements"
)

for item in results:

    print("=" * 80)
    print("Score:", item["score"])
    print(item["text"][:500])

retriever.client.close()