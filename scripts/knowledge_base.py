#!/usr/bin/env python3
"""
Knowledge Base Infrastructure for Local AI Studio Research
SQLite database + Knowledge Graph (entities, triplets) + Wiki index
"""

import sqlite3
import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, asdict
import hashlib

DB_PATH = Path(__file__).parent.parent / "db" / "knowledge.db"
WIKI_ROOT = Path(__file__).parent.parent / "wiki"

@dataclass
class Entity:
    id: str
    type: str  # Service, Model, Hardware, Concept, Person, Organization, Metric
    name: str
    canonical_name: str
    description: str
    attributes: Dict[str, Any]  # JSON
    source_urls: List[str]
    confidence: float  # 0-10
    created_at: str
    updated_at: str

@dataclass
class Triplet:
    id: str
    subject_id: str
    predicate: str  # has_price, provides_gpu, supports_cuda, requires_vram, alternative_to, etc.
    object_id: str
    object_value: Optional[str] = None  # For literal objects (prices, versions, etc.)
    confidence: float = 5.0
    source_url: str = ""
    evidence: str = ""
    created_at: str = ""

@dataclass
class Document:
    id: str
    title: str
    type: str  # research_report, pricing_page, docs, blog, benchmark
    source_url: str
    content_hash: str
    summary: str
    markdown_path: str
    entities_mentioned: List[str]  # entity IDs
    confidence: float
    fetched_at: str

@dataclass
class Source:
    id: str
    url: str
    title: str
    type: str  # official_docs, pricing_page, blog, benchmark, forum, github
    credibility: float  # 0-10
    last_verified: str
    notes: str = ""

class KnowledgeBase:
    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript("""
                PRAGMA foreign_keys = ON;
                
                CREATE TABLE IF NOT EXISTS entities (
                    id TEXT PRIMARY KEY,
                    type TEXT NOT NULL,
                    name TEXT NOT NULL,
                    canonical_name TEXT NOT NULL UNIQUE,
                    description TEXT,
                    attributes TEXT,  -- JSON
                    source_urls TEXT,  -- JSON array
                    confidence REAL DEFAULT 5.0,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_entities_type ON entities(type);
                CREATE INDEX IF NOT EXISTS idx_entities_canonical ON entities(canonical_name);
                
                CREATE TABLE IF NOT EXISTS triplets (
                    id TEXT PRIMARY KEY,
                    subject_id TEXT NOT NULL,
                    predicate TEXT NOT NULL,
                    object_id TEXT,
                    object_value TEXT,
                    confidence REAL DEFAULT 5.0,
                    source_url TEXT,
                    evidence TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (subject_id) REFERENCES entities(id),
                    FOREIGN KEY (object_id) REFERENCES entities(id)
                );
                
                CREATE INDEX IF NOT EXISTS idx_triplets_subject ON triplets(subject_id);
                CREATE INDEX IF NOT EXISTS idx_triplets_predicate ON triplets(predicate);
                CREATE INDEX IF NOT EXISTS idx_triplets_object ON triplets(object_id);
                
                CREATE TABLE IF NOT EXISTS documents (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    type TEXT NOT NULL,
                    source_url TEXT NOT NULL,
                    content_hash TEXT NOT NULL,
                    summary TEXT,
                    markdown_path TEXT,
                    entities_mentioned TEXT,  -- JSON array of entity IDs
                    confidence REAL DEFAULT 5.0,
                    fetched_at TEXT NOT NULL
                );
                
                CREATE INDEX IF NOT EXISTS idx_documents_url ON documents(source_url);
                CREATE INDEX IF NOT EXISTS idx_documents_type ON documents(type);
                
                CREATE TABLE IF NOT EXISTS sources (
                    id TEXT PRIMARY KEY,
                    url TEXT NOT NULL UNIQUE,
                    title TEXT,
                    type TEXT,
                    credibility REAL DEFAULT 5.0,
                    last_verified TEXT NOT NULL,
                    notes TEXT
                );
                
                CREATE INDEX IF NOT EXISTS idx_sources_url ON sources(url);
                
                CREATE TABLE IF NOT EXISTS wiki_index (
                    id TEXT PRIMARY KEY,
                    entity_id TEXT,
                    document_id TEXT,
                    section_path TEXT,  -- e.g., "research/gpu_providers/runpod"
                    title TEXT,
                    content_preview TEXT,
                    tags TEXT,  -- JSON array
                    updated_at TEXT NOT NULL,
                    FOREIGN KEY (entity_id) REFERENCES entities(id),
                    FOREIGN KEY (document_id) REFERENCES documents(id)
                );
                
                CREATE INDEX IF NOT EXISTS idx_wiki_entity ON wiki_index(entity_id);
                CREATE INDEX IF NOT EXISTS idx_wiki_path ON wiki_index(section_path);
            """)

    def _now(self) -> str:
        return datetime.utcnow().isoformat() + "Z"

    def _hash_content(self, content: str) -> str:
        return hashlib.sha256(content.encode()).hexdigest()[:16]

    # ========== ENTITIES ==========
    def upsert_entity(self, entity: Entity) -> str:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO entities (id, type, name, canonical_name, description, attributes, source_urls, confidence, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(canonical_name) DO UPDATE SET
                    type=excluded.type,
                    name=excluded.name,
                    description=excluded.description,
                    attributes=excluded.attributes,
                    source_urls=excluded.source_urls,
                    confidence=excluded.confidence,
                    updated_at=excluded.updated_at
            """, (
                entity.id, entity.type, entity.name, entity.canonical_name,
                entity.description, json.dumps(entity.attributes),
                json.dumps(entity.source_urls), entity.confidence,
                entity.created_at, entity.updated_at
            ))
        return entity.id

    def get_entity(self, entity_id: str) -> Optional[Entity]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("SELECT * FROM entities WHERE id = ?", (entity_id,)).fetchone()
            if row:
                return Entity(
                    id=row["id"], type=row["type"], name=row["name"],
                    canonical_name=row["canonical_name"], description=row["description"],
                    attributes=json.loads(row["attributes"] or "{}"),
                    source_urls=json.loads(row["source_urls"] or "[]"),
                    confidence=row["confidence"], created_at=row["created_at"],
                    updated_at=row["updated_at"]
                )
        return None

    def find_entities(self, type_: str = None, name_contains: str = None) -> List[Entity]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            sql = "SELECT * FROM entities WHERE 1=1"
            params = []
            if type_:
                sql += " AND type = ?"
                params.append(type_)
            if name_contains:
                sql += " AND (name LIKE ? OR canonical_name LIKE ?)"
                params.extend([f"%{name_contains}%", f"%{name_contains}%"])
            rows = conn.execute(sql, params).fetchall()
            return [Entity(
                id=r["id"], type=r["type"], name=r["name"],
                canonical_name=r["canonical_name"], description=r["description"],
                attributes=json.loads(r["attributes"] or "{}"),
                source_urls=json.loads(r["source_urls"] or "[]"),
                confidence=r["confidence"], created_at=r["created_at"],
                updated_at=r["updated_at"]
            ) for r in rows]

    # ========== TRIPLETS ==========
    def upsert_triplet(self, triplet: Triplet) -> str:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO triplets (id, subject_id, predicate, object_id, object_value, confidence, source_url, evidence, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    subject_id=excluded.subject_id,
                    predicate=excluded.predicate,
                    object_id=excluded.object_id,
                    object_value=excluded.object_value,
                    confidence=excluded.confidence,
                    source_url=excluded.source_url,
                    evidence=excluded.evidence
            """, (
                triplet.id, triplet.subject_id, triplet.predicate,
                triplet.object_id, triplet.object_value,
                triplet.confidence, triplet.source_url, triplet.evidence,
                triplet.created_at
            ))
        return triplet.id

    def get_triplets(self, subject_id: str = None, predicate: str = None, object_id: str = None) -> List[Triplet]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            sql = "SELECT * FROM triplets WHERE 1=1"
            params = []
            if subject_id:
                sql += " AND subject_id = ?"
                params.append(subject_id)
            if predicate:
                sql += " AND predicate = ?"
                params.append(predicate)
            if object_id:
                sql += " AND object_id = ?"
                params.append(object_id)
            rows = conn.execute(sql, params).fetchall()
            return [Triplet(
                id=r["id"], subject_id=r["subject_id"], predicate=r["predicate"],
                object_id=r["object_id"], object_value=r["object_value"],
                confidence=r["confidence"], source_url=r["source_url"],
                evidence=r["evidence"], created_at=r["created_at"]
            ) for r in rows]

    # ========== DOCUMENTS ==========
    def upsert_document(self, doc: Document) -> str:
        with sqlite3.connect(self.db_path) as conn:
            # Check if document with same source_url exists
            existing = conn.execute("SELECT id FROM documents WHERE source_url = ?", (doc.source_url,)).fetchone()
            if existing:
                # Update existing
                conn.execute("""
                    UPDATE documents SET
                        title=?, type=?, content_hash=?, summary=?, markdown_path=?, entities_mentioned=?, confidence=?, fetched_at=?
                    WHERE source_url=?
                """, (
                    doc.title, doc.type, doc.content_hash, doc.summary, doc.markdown_path,
                    json.dumps(doc.entities_mentioned), doc.confidence, doc.fetched_at,
                    doc.source_url
                ))
                return existing[0]
            else:
                # Insert new
                conn.execute("""
                    INSERT INTO documents (id, title, type, source_url, content_hash, summary, markdown_path, entities_mentioned, confidence, fetched_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    doc.id, doc.title, doc.type, doc.source_url, doc.content_hash,
                    doc.summary, doc.markdown_path, json.dumps(doc.entities_mentioned),
                    doc.confidence, doc.fetched_at
                ))
                return doc.id

    def get_document(self, doc_id: str) -> Optional[Document]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute("SELECT * FROM documents WHERE id = ?", (doc_id,)).fetchone()
            if row:
                return Document(
                    id=row["id"], title=row["title"], type=row["type"],
                    source_url=row["source_url"], content_hash=row["content_hash"],
                    summary=row["summary"], markdown_path=row["markdown_path"],
                    entities_mentioned=json.loads(row["entities_mentioned"] or "[]"),
                    confidence=row["confidence"], fetched_at=row["fetched_at"]
                )
        return None

    # ========== SOURCES ==========
    def upsert_source(self, source: Source) -> str:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO sources (id, url, title, type, credibility, last_verified, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(url) DO UPDATE SET
                    title=excluded.title,
                    type=excluded.type,
                    credibility=excluded.credibility,
                    last_verified=excluded.last_verified,
                    notes=excluded.notes
            """, (source.id, source.url, source.title, source.type, source.credibility, source.last_verified, source.notes))
        return source.id

    # ========== WIKI INDEX ==========
    def upsert_wiki_entry(self, entry_id: str, entity_id: str = None, document_id: str = None,
                          section_path: str = "", title: str = "", content_preview: str = "",
                          tags: List[str] = None) -> str:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO wiki_index (id, entity_id, document_id, section_path, title, content_preview, tags, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    entity_id=excluded.entity_id,
                    document_id=excluded.document_id,
                    section_path=excluded.section_path,
                    title=excluded.title,
                    content_preview=excluded.content_preview,
                    tags=excluded.tags,
                    updated_at=excluded.updated_at
            """, (entry_id, entity_id, document_id, section_path, title, content_preview,
                  json.dumps(tags or []), self._now()))
        return entry_id

    def search_wiki(self, query: str = None, entity_id: str = None, section_prefix: str = None) -> List[Dict]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            sql = "SELECT * FROM wiki_index WHERE 1=1"
            params = []
            if entity_id:
                sql += " AND entity_id = ?"
                params.append(entity_id)
            if section_prefix:
                sql += " AND section_path LIKE ?"
                params.append(f"{section_prefix}%")
            if query:
                sql += " AND (title LIKE ? OR content_preview LIKE ? OR tags LIKE ?)"
                params.extend([f"%{query}%", f"%{query}%", f"%{query}%"])
            rows = conn.execute(sql, params).fetchall()
            return [dict(r) for r in rows]

    # ========== HIGH-LEVEL HELPERS ==========
    def add_research_finding(self, title: str, content: str, source_url: str, source_type: str,
                             entities: List[Entity], triplets: List[Triplet],
                             section_path: str, tags: List[str] = None,
                             confidence: float = 7.0) -> Tuple[str, str]:
        """Add a complete research finding with entities, triplets, document, and wiki entry."""
        doc_id = str(uuid.uuid4())
        content_hash = self._hash_content(content)
        
        # Save markdown
        md_path = WIKI_ROOT / "research" / f"{section_path.replace('/', '_')}_{doc_id[:8]}.md"
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(content, encoding="utf-8")
        
        # Upsert entities
        for ent in entities:
            self.upsert_entity(ent)
        
        # Upsert triplets
        for trip in triplets:
            self.upsert_triplet(trip)
        
        # Document
        doc = Document(
            id=doc_id, title=title, type="research_report", source_url=source_url,
            content_hash=content_hash, summary=content[:500], markdown_path=str(md_path),
            entities_mentioned=[e.id for e in entities], confidence=confidence,
            fetched_at=self._now()
        )
        self.upsert_document(doc)
        
        # Source
        src = Source(
            id=str(uuid.uuid4()), url=source_url, title=title, type=source_type,
            credibility=confidence, last_verified=self._now(),
            notes=f"Auto-added from research: {section_path}"
        )
        self.upsert_source(src)
        
        # Wiki index
        wiki_id = str(uuid.uuid4())
        self.upsert_wiki_entry(
            wiki_id, entity_id=entities[0].id if entities else None,
            document_id=doc_id, section_path=section_path, title=title,
            content_preview=content[:300], tags=tags
        )
        
        return doc_id, wiki_id

    def export_knowledge_graph(self, output_path: Path = None) -> Dict:
        """Export full knowledge graph as JSON for visualization."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            entities = [dict(r) for r in conn.execute("SELECT * FROM entities").fetchall()]
            triplets = [dict(r) for r in conn.execute("SELECT * FROM triplets").fetchall()]
            for e in entities:
                e["attributes"] = json.loads(e["attributes"] or "{}")
                e["source_urls"] = json.loads(e["source_urls"] or "[]")
        result = {"entities": entities, "triplets": triplets, "exported_at": self._now()}
        if output_path:
            output_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        return result


def create_entity(type_: str, name: str, description: str = "", attributes: Dict = None,
                  source_urls: List[str] = None, confidence: float = 7.0) -> Entity:
    """Helper to create an entity with auto-generated ID and canonical name."""
    canonical = name.lower().replace(" ", "_").replace(".", "").replace("/", "_")
    return Entity(
        id=str(uuid.uuid4()), type=type_, name=name, canonical_name=canonical,
        description=description, attributes=attributes or {},
        source_urls=source_urls or [], confidence=confidence,
        created_at=datetime.utcnow().isoformat() + "Z",
        updated_at=datetime.utcnow().isoformat() + "Z"
    )


def create_triplet(subject_id: str, predicate: str, object_id: str = None,
                   object_value: str = None, confidence: float = 7.0,
                   source_url: str = "", evidence: str = "") -> Triplet:
    """Helper to create a triplet."""
    return Triplet(
        id=str(uuid.uuid4()), subject_id=subject_id, predicate=predicate,
        object_id=object_id, object_value=object_value,
        confidence=confidence, source_url=source_url, evidence=evidence,
        created_at=datetime.utcnow().isoformat() + "Z"
    )


if __name__ == "__main__":
    # Demo / test
    kb = KnowledgeBase()
    print(f"Database initialized at {DB_PATH}")
    
    # Test entities
    runpod = create_entity("Service", "RunPod", "GPU cloud platform with per-second billing",
        attributes={"gpu_types": ["RTX 3090", "RTX 4090", "A100", "H100"], "billing": "per_second"},
        source_urls=["https://runpod.io/pricing"], confidence=9.0)
    kb.upsert_entity(runpod)
    
    rtx4090 = create_entity("Hardware", "RTX 4090 24GB", "Consumer GPU with 24GB VRAM",
        attributes={"vram_gb": 24, "cuda_cores": 16384, "tensor_cores": 512, "architecture": "Ada Lovelace"},
        source_urls=["https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/"], confidence=10.0)
    kb.upsert_entity(rtx4090)
    
    # Test triplet
    kb.upsert_triplet(create_triplet(runpod.id, "provides_gpu", rtx4090.id,
        confidence=9.0, source_url="https://runpod.io/pricing",
        evidence="RunPod pricing page lists RTX 4090 24GB at $0.44/hr"))
    
    # Export
    kg = kb.export_knowledge_graph(WIKI_ROOT.parent / "db" / "knowledge_graph.json")
    print(f"Exported {len(kg['entities'])} entities, {len(kg['triplets'])} triplets")
    print("Knowledge base ready!")