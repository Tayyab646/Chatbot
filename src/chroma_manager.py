from pathlib import Path
import hashlib
import math
import re

import chromadb

from src.data_loader import row_to_metadata


class HashEmbeddingFunction:
    """
    Lightweight local embedding function for the small classroom dataset.

    This avoids a large sentence-transformers/PyTorch install while still giving
    ChromaDB stable semantic-ish vectors based on the words in each laptop text.
    """

    def __init__(self, dimensions=384):
        self.dimensions = dimensions

    def __call__(self, input):
        return [self._embed(text) for text in input]

    def embed_documents(self, input):
        return self(input)

    def embed_query(self, input):
        return self(input)

    def name(self):
        return "hash_embedding_function"

    def _embed(self, text):
        vector = [0.0] * self.dimensions
        tokens = re.findall(r"[a-z0-9]+", str(text).lower())

        for token in tokens:
            digest = hashlib.md5(token.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "little") % self.dimensions
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[index] += sign

        norm = math.sqrt(sum(value * value for value in vector))
        if norm:
            vector = [value / norm for value in vector]

        return vector


class ChromaManager:
    """
    Handles ChromaDB setup, insertion, and retrieval.
    """

    def __init__(
        self,
        persist_dir="chroma_db",
        collection_name="laptop_recommendations",
        model_name="local-hash-embedding",
    ):
        self.persist_dir = str(Path(persist_dir))
        self.collection_name = collection_name
        self.model_name = model_name

        self.embedding_function = HashEmbeddingFunction()

        self.client = chromadb.PersistentClient(path=self.persist_dir)

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_function,
            metadata={"description": "Laptop recommendation dataset embeddings"},
        )

    def count(self):
        return self.collection.count()

    def reset_collection(self):
        """
        Delete and recreate the collection.
        """
        try:
            self.client.delete_collection(self.collection_name)
        except Exception:
            pass

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_function,
            metadata={"description": "Laptop recommendation dataset embeddings"},
        )

    def build_from_dataframe(self, df, rebuild=False):
        """
        Store laptop descriptions and metadata in ChromaDB.
        """
        if rebuild:
            self.reset_collection()

        if self.collection.count() > 0 and not rebuild:
            return {
                "status": "skipped",
                "message": "ChromaDB already contains data. Use rebuild to refresh it.",
                "count": self.collection.count(),
            }

        ids = []
        documents = []
        metadatas = []

        for _, row in df.iterrows():
            ids.append(f"laptop_{row['id']}")
            documents.append(str(row["description"]))
            metadatas.append(row_to_metadata(row))

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
        )

        return {
            "status": "success",
            "message": f"Added {len(ids)} laptop records to ChromaDB.",
            "count": self.collection.count(),
        }

    def search(self, query, n_results=10):
        """
        Search ChromaDB using a natural language query.
        """
        if self.collection.count() == 0:
            return []

        results = self.collection.query(
            query_texts=[query],
            n_results=n_results,
            include=["documents", "metadatas", "distances"],
        )

        output = []

        ids = results.get("ids", [[]])[0]
        docs = results.get("documents", [[]])[0]
        metas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for i in range(len(ids)):
            output.append(
                {
                    "id": ids[i],
                    "document": docs[i],
                    "metadata": metas[i],
                    "distance": distances[i],
                }
            )

        return output
