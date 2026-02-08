
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance

try:
    qdrant = QdrantClient("http://localhost:6333")
    qdrant.recreate_collection(
        collection_name="demo_collection",
        vectors_config=VectorParams(size=128, distance=Distance.COSINE)
    )
    USING_QDRANT = True
except Exception:
    print("⚠️  Qdrant not available. Falling back to in-memory list.")
    USING_QDRANT = False
