from qdrant_client import QdrantClient

qdrant_client = QdrantClient(
    url="https://6f29e128-fc00-4d5a-abe8-cabb3487d4e3.eu-west-2-0.aws.cloud.qdrant.io:6333", 
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6YmVkYjYwMmYtMzFhZC00YzJkLThiYTgtYTExNTJkMTg2NGMxIn0.tZyDcyt6SjdTo2ZlrxZ2Et6MI36I2cm-_rsa3ET0zhg",
)

print(qdrant_client.get_collections())