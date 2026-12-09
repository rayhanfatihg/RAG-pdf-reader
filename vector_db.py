from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, CollectionStatus

class QdrantStorage: 
    def __init__(self, url="http://localhost:6333", collections="docs", dimension=3072):
        self.client = QdrantClient(url=url, timeout=30)
        self.collection = collections
        self.dimension = dimension
        self._ensure_collection_exists()
        if not self.client.collection_exists(collection_name=self.collection):
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(size=self.dimension, distance=Distance.COSINE)
            )

    def upsert(self, ids, vectors, payloads):
        points = [PointStruct(id=ids[i], vector=vectors[i], payload=payloads[i]) for i in range(len(ids))]
        self.client.upsert(self.collection, points=points)

    def search(self, query_vector, top_k: int =5):
        search_result = self.client.search(
            collection_name=self.collection,
            query_vector=query_vector,
            with_payload=True,
            limit= top_k
        )
        contexts = []
        sources = set()
        for hit in search_result:
            payload = getattr(hit, "payload", None) or {}
            text = payload.get("text", "")
            source = payload.get("source", "")
            if text : 
                contexts.append(text)
                sources.add(source)
          
        return contexts, sources