#!/usr/bin/env python3
"""
OceanBase SeekDB 语义检索简单 Demo。
演示：连接 seekdb → 建 collection → 插入文档 → 用文本做向量查询并打印结果。
默认连接本地 Docker 启动的 seekdb（127.0.0.1:2881）。
"""
import os
import pyseekdb

# 连接方式：若设置 SEEKDB_PATH 且为 Linux 可用嵌入式，否则用服务器模式（Docker seekdb）
SEEKDB_PATH = os.environ.get("SEEKDB_PATH")
DATABASE = "test"
COLLECTION_NAME = "demo_docs"

def get_client():
    if SEEKDB_PATH:
        # 嵌入式模式（仅 Linux 支持）
        return pyseekdb.Client(path=SEEKDB_PATH, database=DATABASE)
    return pyseekdb.Client(
        host="127.0.0.1",
        port=2881,
        database=DATABASE,
        user="root",
        password="",
    )

def main():
    print("连接 SeekDB...")
    client = get_client()

    print(f"创建 / 获取 Collection: {COLLECTION_NAME}")
    collection = client.get_or_create_collection(COLLECTION_NAME)

    documents = [
        "Machine learning is a subset of artificial intelligence",
        "Python is a popular programming language for data science",
        "Vector databases enable semantic search",
        "Neural networks are inspired by the human brain",
        "Natural language processing helps computers understand text",
    ]
    ids = [f"doc_{i+1}" for i in range(len(documents))]
    metadatas = [
        {"topic": "AI"},
        {"topic": "Programming"},
        {"topic": "Database"},
        {"topic": "AI"},
        {"topic": "NLP"},
    ]

    print("插入文档...")
    collection.add(ids=ids, documents=documents, metadatas=metadatas)

    query_text = "artificial intelligence and machine learning"
    print(f"\n查询: \"{query_text}\"")
    results = collection.query(query_texts=query_text, n_results=3)

    print("\n检索结果 (Top 3):")
    for i in range(len(results["ids"][0])):
        doc_id = results["ids"][0][i]
        dists = (results.get("distances") or [[]])[0]
        dist = dists[i] if i < len(dists) else None
        docs = (results.get("documents") or [[]])[0]
        doc = (docs[i] or "")[:80]
        metas = (results.get("metadatas") or [[]])[0]
        meta = metas[i] if i < len(metas) else {}
        if dist is not None:
            print(f"  [{i+1}] id={doc_id}, distance={dist:.4f}")
        else:
            print(f"  [{i+1}] id={doc_id}")
        print(f"      doc: {doc}...")
        print(f"      meta: {meta}")

    print("\nDemo 完成。")

if __name__ == "__main__":
    main()
