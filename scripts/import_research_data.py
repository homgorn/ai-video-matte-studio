#!/usr/bin/env python3
"""
Import all research data from YAML/TTL files into the SQLite knowledge base.
This integrates the subagent's comprehensive research into our structured KB.
"""

import sys
import yaml
import re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from knowledge_base import KnowledgeBase, create_entity, create_triplet, WIKI_ROOT
import uuid
from datetime import datetime

kb = KnowledgeBase()

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def parse_ttl_price(ttl_line):
    """Extract price value from TTL line like: prop:pricePerHour provider:runpod_secure "0.50"^^xsd:decimal ;"""
    match = re.search(r'"([^"]+)"\^\^xsd:decimal', ttl_line)
    if match:
        return float(match.group(1))
    return None

def parse_ttl_value(ttl_line, pattern):
    """Extract value from TTL line."""
    match = re.search(pattern, ttl_line)
    if match:
        return match.group(1)
    return None

def load_entities_yaml():
    """Load entities from YAML file."""
    yaml_path = WIKI_ROOT.parent / "knowledge_base" / "kg" / "entities.yaml"
    with open(yaml_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def load_triplets_ttl():
    """Load triplets from TTL file."""
    ttl_path = WIKI_ROOT.parent / "knowledge_base" / "kg" / "triplets.ttl"
    with open(ttl_path, 'r', encoding='utf-8') as f:
        return f.read()

# ============================================================
# IMPORT ENTITIES FROM YAML
# ============================================================

def import_entities(data):
    """Import all entities from the YAML data."""
    entity_map = {}  # original_id -> kb_entity_id
    
    # GPU entities
    for gpu in data.get('gpus', []):
        props = gpu.get('properties', {})
        # Build attributes dict
        attrs = {k: v for k, v in props.items() if not k.startswith('price_')}
        # Price attributes
        for k, v in props.items():
            if k.startswith('price_') and v is not None:
                attrs[k] = v
        
        ent = create_entity(
            type_="Hardware",
            name=gpu.get('label', gpu['id']),
            description=f"{gpu.get('label', 'GPU')} - {props.get('architecture', 'Unknown')} architecture, {props.get('vram_gb', '?')} GB VRAM",
            attributes=attrs,
            source_urls=[],  # Will be added from providers
            confidence=9.0
        )
        kb.upsert_entity(ent)
        entity_map[gpu['id']] = ent.id
        print(f"  Imported GPU: {ent.name} ({ent.id[:8]})")
    
    # Model entities
    for model in data.get('models', []):
        props = model.get('properties', {})
        ent = create_entity(
            type_="Model",
            name=model.get('label', model['id']),
            description=f"{model.get('label', 'Model')} - {props.get('task', 'Unknown task')}, {props.get('size_gb', '?')} GB",
            attributes=props,
            source_urls=[
                props.get('github_repo', ''),
                f"https://huggingface.co/{props.get('huggingface_id', '')}"
            ] if props.get('huggingface_id') else [props.get('github_repo', '')],
            confidence=9.5
        )
        kb.upsert_entity(ent)
        entity_map[model['id']] = ent.id
        print(f"  Imported Model: {ent.name} ({ent.id[:8]})")
    
    # Pipeline entities
    for pipeline in data.get('pipelines', []):
        props = pipeline.get('properties', {})
        ent = create_entity(
            type_="Concept",
            name=pipeline.get('label', pipeline['id']),
            description=pipeline.get('label', 'Pipeline'),
            attributes=props,
            source_urls=["file://DEPLOY-LOCAL-AI-STUDIO-WINDOWS.md", "file://GPU_INFERENCE_RESEARCH_REPORT.md"],
            confidence=10.0
        )
        kb.upsert_entity(ent)
        entity_map[pipeline['id']] = ent.id
        print(f"  Imported Pipeline: {ent.name} ({ent.id[:8]})")
    
    # Provider entities
    for provider in data.get('providers', []):
        props = provider.get('properties', {})
        ent = create_entity(
            type_="Service",
            name=provider.get('label', provider['id']),
            description=provider.get('label', 'Provider'),
            attributes=props,
            source_urls=[props.get('website', '')] if props.get('website') else [],
            confidence=9.0
        )
        kb.upsert_entity(ent)
        entity_map[provider['id']] = ent.id
        print(f"  Imported Provider: {ent.name} ({ent.id[:8]})")
    
    return entity_map

# ============================================================
# IMPORT TRIPLETS FROM TTL
# ============================================================

def import_triplets(ttl_content, entity_map):
    """Import triplets from TTL content."""
    lines = ttl_content.split('\n')
    current_subject = None
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        
        # Check for subject definition (e.g., "gpu:rtx_3090 prop:hasVRAM ...")
        if 'prop:' in line and not line.startswith('prop:'):
            parts = line.split('prop:')
            subject_part = parts[0].strip()
            # Extract subject ID
            if ':' in subject_part:
                prefix, subject_id = subject_part.split(':', 1)
                subject_id = f"{prefix}:{subject_id}"
            else:
                subject_id = subject_part
            
            # Map to KB entity ID
            kb_subject_id = entity_map.get(subject_id)
            if not kb_subject_id:
                # Try partial match
                for orig_id, kb_id in entity_map.items():
                    if orig_id.endswith(subject_id.split(':')[-1]):
                        kb_subject_id = kb_id
                        break
            
            if kb_subject_id:
                current_subject = kb_subject_id
                
                # Process all properties in this line and subsequent lines
                # For simplicity, process the whole block
                pass
    
    # Better approach: parse the TTL properly
    # Let's parse it as a whole
    import_triplets_from_ttl(ttl_content, entity_map)

def import_triplets_from_ttl(ttl_content, entity_map):
    """Parse TTL and create triplets."""
    # Simple regex-based parsing for our specific format
    # Pattern: subject prop:predicate value ;
    
    # First, find all subject blocks
    blocks = re.split(r'\n(?=gpu:|model:|pipeline:|provider:)', ttl_content)
    
    for block in blocks:
        block = block.strip()
        if not block or block.startswith('#'):
            continue
        
        # Extract subject
        first_line = block.split('\n')[0]
        subject_match = re.match(r'(\w+:\w+)', first_line)
        if not subject_match:
            continue
        
        subject_uri = subject_match.group(1)
        # Map to our entity IDs
        kb_subject_id = entity_map.get(subject_uri)
        if not kb_subject_id:
            # Try partial match
            short_id = subject_uri.split(':')[-1]
            for orig_id, kb_id in entity_map.items():
                if short_id in orig_id:
                    kb_subject_id = kb_id
                    break
        
        if not kb_subject_id:
            continue
        
        # Parse all predicates in this block
        # Pattern: prop:predicate "value"^^xsd:type ;
        pred_pattern = r'prop:(\w+)\s+"([^"]+)"\^\^xsd:(\w+)'
        for match in re.finditer(pred_pattern, block):
            predicate, value, dtype = match.groups()
            
            # Convert value based on type
            if dtype in ['integer', 'decimal']:
                try:
                    value = float(value) if dtype == 'decimal' else int(value)
                except:
                    pass
            
            kb.upsert_triplet(create_triplet(
                kb_subject_id, 
                f"prop_{predicate}", 
                None, 
                object_value=str(value),
                confidence=9.0,
                source_url="knowledge_base/kg/triplets.ttl"
            ))
        
        # Pattern: prop:predicate "value" ; (no type)
        pred_pattern2 = r'prop:(\w+)\s+"([^"]+)"\s*[;.]'
        for match in re.finditer(pred_pattern2, block):
            predicate, value = match.groups()
            # Skip if already captured with type
            if not re.search(rf'prop:{predicate}\s+"{re.escape(value)}"\^\^', block):
                kb.upsert_triplet(create_triplet(
                    kb_subject_id,
                    f"prop_{predicate}",
                    None,
                    object_value=value,
                    confidence=9.0,
                    source_url="knowledge_base/kg/triplets.ttl"
                ))
        
        # Pattern: prop:predicate object_uri ; (object reference)
        pred_pattern3 = r'prop:(\w+)\s+(provider:\w+|gpu:\w+|model:\w+)'
        for match in re.finditer(pred_pattern3, block):
            predicate, object_uri = match.groups()
            kb_object_id = entity_map.get(object_uri)
            if kb_object_id:
                kb.upsert_triplet(create_triplet(
                    kb_subject_id,
                    f"prop_{predicate}",
                    kb_object_id,
                    confidence=9.0,
                    source_url="knowledge_base/kg/triplets.ttl"
                ))
        
        # Pattern: prop:predicate obj1, obj2, obj3 ;
        pred_pattern4 = r'prop:(\w+)\s+((?:provider:\w+|gpu:\w+|model:\w+)(?:\s*,\s*(?:provider:\w+|gpu:\w+|model:\w+))*)'
        for match in re.finditer(pred_pattern4, block):
            predicate, objects_str = match.groups()
            objects = [o.strip() for o in objects_str.split(',')]
            for obj_uri in objects:
                kb_object_id = entity_map.get(obj_uri)
                if kb_object_id:
                    kb.upsert_triplet(create_triplet(
                        kb_subject_id,
                        f"prop_{predicate}",
                        kb_object_id,
                        confidence=9.0,
                        source_url="knowledge_base/kg/triplets.ttl"
                    ))


# ============================================================
# IMPORT MAIN RESEARCH REPORT AS DOCUMENT
# ============================================================

def import_main_report():
    """Import the main research report as a document."""
    report_path = WIKI_ROOT.parent / "GPU_INFERENCE_RESEARCH_REPORT.md"
    with open(report_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    import hashlib
    content_hash = hashlib.sha256(content.encode()).hexdigest()[:16]
    
    doc_id = str(uuid.uuid4())
    md_path = WIKI_ROOT / "research" / "GPU_INFERENCE_RESEARCH_REPORT.md"
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(content, encoding="utf-8")
    
    from knowledge_base import Document
    doc = Document(
        id=doc_id,
        title="Comprehensive Remote GPU Inference Research Report",
        type="research_report",
        source_url="deep_research_agent",
        content_hash=content_hash,
        summary=content[:500],
        markdown_path=str(md_path),
        entities_mentioned=[e.id for e in kb.find_entities()],
        confidence=9.5,
        fetched_at=datetime.utcnow().isoformat() + "Z"
    )
    kb.upsert_document(doc)
    
    # Wiki entry
    wiki_id = str(uuid.uuid4())
    kb.upsert_wiki_entry(
        wiki_id, 
        document_id=doc_id,
        section_path="research/gpu_inference_report",
        title="GPU Inference Research Report",
        content_preview=content[:300],
        tags=["research", "gpu", "inference", "cost", "decision_matrix"]
    )
    print(f"  Imported main research report")


# ============================================================
# IMPORT KNOWLEDGE BASE WIKI FILES
# ============================================================

def import_kb_wiki():
    """Import wiki files from knowledge_base/wiki subfolder."""
    kb_wiki_root = WIKI_ROOT.parent / "knowledge_base" / "wiki"
    
    for md_file in kb_wiki_root.rglob("*.md"):
        rel_path = md_file.relative_to(kb_wiki_root)
        section_path = str(rel_path).replace('.md', '').replace('\\', '/')
        
        content = md_file.read_text(encoding='utf-8')
        import hashlib
        content_hash = hashlib.sha256(content.encode()).hexdigest()[:16]
        
        doc_id = str(uuid.uuid4())
        # Copy to main wiki/research
        target_path = WIKI_ROOT / "research" / f"{section_path}.md"
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(content, encoding="utf-8")
        
        from knowledge_base import Document
        doc = Document(
            id=doc_id,
            title=md_file.stem.replace('-', ' ').replace('_', ' ').title(),
            type="wiki_page",
            source_url=f"knowledge_base/wiki/{section_path}",
            content_hash=content_hash,
            summary=content[:500],
            markdown_path=str(target_path),
            entities_mentioned=[],
            confidence=8.5,
            fetched_at=datetime.utcnow().isoformat() + "Z"
        )
        kb.upsert_document(doc)
        
        wiki_id = str(uuid.uuid4())
        kb.upsert_wiki_entry(
            wiki_id,
            document_id=doc_id,
            section_path=f"research/{section_path}",
            title=md_file.stem.replace('-', ' ').title(),
            content_preview=content[:300],
            tags=["wiki", "kb"]
        )
    print(f"  Imported KB wiki files")


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("IMPORTING RESEARCH DATA INTO KNOWLEDGE BASE")
    print("=" * 60)
    
    # 1. Load and import entities
    print("\n1. Loading entities from YAML...")
    data = load_entities_yaml()
    entity_map = import_entities(data)
    print(f"   Total entities imported: {len(entity_map)}")
    
    # 2. Load and import triplets
    print("\n2. Loading triplets from TTL...")
    ttl_content = load_triplets_ttl()
    import_triplets_from_ttl(ttl_content, entity_map)
    print(f"   Triplets imported from TTL")
    
    # 3. Import main research report
    print("\n3. Importing main research report...")
    import_main_report()
    
    # 4. Import KB wiki files
    print("\n4. Importing KB wiki files...")
    import_kb_wiki()
    
    # 5. Export final knowledge graph
    print("\n5. Exporting knowledge graph...")
    kg = kb.export_knowledge_graph(WIKI_ROOT.parent / "db" / "knowledge_graph.json")
    print(f"   Entities: {len(kg['entities'])}, Triplets: {len(kg['triplets'])}")
    
    # 6. Regenerate wiki
    print("\n6. Regenerating wiki...")
    import subprocess
    result = subprocess.run(["python", "wiki_generator.py"], capture_output=True, text=True, cwd=Path(__file__).parent)
    print(result.stdout)
    if result.stderr and "DeprecationWarning" not in result.stderr:
        print("Warnings:", result.stderr)
    
    print("\n" + "=" * 60)
    print("IMPORT COMPLETE!")
    print("=" * 60)
    print(f"Knowledge base: {WIKI_ROOT.parent / 'db' / 'knowledge.db'}")
    print(f"Wiki root: {WIKI_ROOT}")
    print(f"Knowledge graph: {WIKI_ROOT.parent / 'db' / 'knowledge_graph.json'}")