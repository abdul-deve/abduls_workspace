# 🔒 Pure Python RAG Pipeline

## 1. Core Concept

RAG = **meaning → representation → memory → relevance → interpretation**

Every stage transforms **objects with metadata**, not raw strings. Metadata is the backbone that keeps retrieval grounded and LLM generation reliable.

`types.py` defines **all the key data structures** used in the pipeline — it is the **constitution** of your system.



## 2. Module Responsibilities

| Module               | Responsibility                                                        | Key Notes                                                                         |
| -------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| **types.py**         | Defines internal data structures: `Document`, `Chunk`, `VectorRecord` | Ensures all modules agree on data shapes and metadata; prevents silent mismatches |
| **data.py**          | Load raw documents                                                    | Returns **Document objects** as defined in `types.py`                             |
| **cleaning_data.py** | Domain-aware text cleaning                                            | Receives and outputs **Document objects**                                         |
| **chunking.py**      | Split document into meaningful chunks                                 | Outputs **Chunk objects** with id, order, parent doc, metadata                    |
| **embedding.py**     | Generate vector embeddings                                            | Receives **Chunk objects**, outputs **VectorRecords**                             |
| **storing.py**       | Store vectors, provide retrieval                                      | Works with **VectorRecords**                                                      |
| **main.py**          | Orchestrates the full flow                                            | Explicit, linear: load → clean → chunk → embed → store → retrieve → generate      |
| **test.py**          | Behavioral tests                                                      | Ensures chunking, embedding, retrieval, and metadata consistency                  |

---

## 3. Metadata & `types.py`

### Defined in `types.py`:

**Document**

* `document_id` (immutable)
* `raw_text` / `clean_text`
* `subject / domain` (immutable)
* `source` (immutable)
* `metadata` (optional dict)

**Chunk**

* `chunk_id` (immutable)
* `text`
* `parent_document_id` (immutable)
* `chunk_order` (immutable)
* `subject` (inherited)
* Optional: `chunk_type`, `semantic_density` (mutable heuristics)

**VectorRecord**

* `chunk_id` (immutable)
* `embedding_vector`
* Metadata (subject, doc_id, optional heuristic fields)

> Every module uses these types to **know exactly what it receives and produces**.
> No assumptions, no silent failures.

---

## 4. Metadata Survival Rules

* **Immutable core**: document_id, chunk_id, chunk_order, subject/domain, source
* **Mutable heuristic**: chunk_type, semantic_density

All flows are **typed**, meaning every module expects objects as defined in `types.py`. This guarantees **pipeline integrity**.

---

## 5. Automated Metadata Assignment

| Field              | How automated                                      |
| ------------------ | -------------------------------------------------- |
| `document_id`      | hash(file path + content)                          |
| `chunk_id`         | `document_id + chunk_index`                        |
| `chunk_order`      | sequential during chunking                         |
| `subject/domain`   | inferred per document (folder, filename, keywords) |
| `source`           | filename, URL, or book title                       |
| `chunk_type`       | heuristic pattern rules (optional)                 |
| `semantic_density` | approximate (symbols/words ratio, equation count)  |

**Note:** All fields flow **through the typed objects**. Core fields never mutate; heuristic fields can be refined.

---

## 6. Data Flow (with `types.py` objects)

```text
Raw Document (file, PDF, text)
        │
        ▼
Document object (types.py) ← data.py
        │
        ▼
Cleaned Document (types.py) ← cleaning_data.py
        │
        ▼
Chunks (types.py) ← chunking.py
        │
        ▼
VectorRecords (types.py) ← embedding.py
        │
        ▼
Indexed Memory ← storing.py
        │
        ▼
Retrieved Chunks → LLM → Answer Generation
