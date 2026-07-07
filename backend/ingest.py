"""
Ingestion script: load Saudi legal texts (PDF/DOCX/TXT) from a folder and
push them into the vector store with proper metadata (law name, article
number) so citations in answers are accurate.

Usage:
    python ingest.py --folder ./data/laws
"""

import argparse
import os
import re

from langchain.schema import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
)

from rag_pipeline import get_rag

LOADERS = {
    ".pdf": PyPDFLoader,
    ".txt": TextLoader,
    ".docx": UnstructuredWordDocumentLoader,
}

ARTICLE_PATTERN = re.compile(r"(المادة\s*\d+|Article\s*\d+)")


def load_file(path: str) -> list[Document]:
    ext = os.path.splitext(path)[1].lower()
    loader_cls = LOADERS.get(ext)
    if not loader_cls:
        print(f"Skipping unsupported file type: {path}")
        return []
    docs = loader_cls(path).load()
    law_name = os.path.splitext(os.path.basename(path))[0]
    for doc in docs:
        doc.metadata["source"] = law_name
        match = ARTICLE_PATTERN.search(doc.page_content)
        if match:
            doc.metadata["article"] = match.group(0)
    return docs


def main(folder: str):
    rag = get_rag()
    all_docs: list[Document] = []
    for root, _, files in os.walk(folder):
        for fname in files:
            path = os.path.join(root, fname)
            all_docs.extend(load_file(path))

    if not all_docs:
        print("No documents found to ingest.")
        return

    count = rag.ingest_documents(all_docs)
    print(f"Ingested {len(all_docs)} source documents -> {count} chunks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", required=True, help="Folder containing legal documents")
    args = parser.parse_args()
    main(args.folder)
