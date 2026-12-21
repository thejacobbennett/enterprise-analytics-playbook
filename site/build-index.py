#!/usr/bin/env python3
"""Refresh the portal navigation and render the playbook's basic Mermaid flowcharts.
Run from any directory using Python 3 with the Graphviz dot executable installed.
Markdown remains the authoritative content. Unsupported flowcharts fail rather
than silently producing an inaccurate diagram; the live portal has a source fallback.
"""
from pathlib import Path
import json, re, subprocess, textwrap, posixpath

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
GROUPS = [
    ("strategy", "Strategy & leadership", "Enterprise strategy, governance, operating models and business enablement."),
    ("architecture", "Architecture", "Semantic modeling, enterprise integration and analytical applications."),
    ("engineering-standards", "Engineering standards", "Development patterns, technical controls and delivery procedures."),
    ("technical-library", "Technical library", "Reusable DAX, UDFs, TMDL, C#, Power Query and SQL examples."),
    ("ai-engineering", "AI engineering", "Responsible enterprise AI and human-reviewed agentic development."),
    ("reference-implementations", "Reference implementations", "Synthetic model labs and practical implementation demonstrations."),
    ("frameworks", "Implementation frameworks", "Reusable discovery, onboarding and production-readiness templates."),
    ("resources", "Visuals & validation", "Architecture diagrams, workflow illustrations and validation scope."),
]
SPECIAL = ["visuals/README.md", "VALIDATION.md"]
BLOCK = re.compile(r"^```mermaid\s*\n(.*?)^\s*```\s*$", re.M | re.S)
NODE = r'([A-Za-z][\w]*)(?:\[\s*"?(.*?)"?\s*\]|\{\s*"?(.*?)"?\s*\})?'
EDGE = re.compile(r"^\s*" + NODE + r"\s*(-->|-\.->|---)(?:\|([^|]+)\|)?\s*" + NODE + r"\s*$")

def q(s):
    return json.dumps(s, ensure_ascii=False)

def render_flow(source, target):
    lines = source.strip().splitlines()
    m = re.fullmatch(r"flowchart\s+(TD|TB|LR|RL|BT)", lines[0].strip())
    if not m:
        raise ValueError("Only simple flowcharts are supported: " + lines[0])
    direction = "TB" if m[1] == "TD" else m[1]
    nodes, edges = {}, []
    for line in lines[1:]:
        if not line.strip() or line.strip().startswith("%%"):
            continue
        m = EDGE.fullmatch(line)
        if not m:
            raise ValueError("Unsupported flowchart statement: " + line)
        a, box_a, dec_a, kind, label, b, box_b, dec_b = m.groups()
        for n, box, dec in [(a, box_a, dec_a), (b, box_b, dec_b)]:
            if box is not None or dec is not None:
                nodes[n] = ((box if box is not None else dec).strip('"'), dec is not None)
            else:
                nodes.setdefault(n, (n, False))
        edges.append((a, b, kind, label))
    dot = ["digraph flow {",
           f'graph [rankdir={direction}, bgcolor="#FFFFFF", pad="0.25", nodesep="0.35", ranksep="0.42", splines=polyline, fontname="Arial"];',
           'node [fontname="Arial", fontsize=13, margin="0.17,0.12", color="#7A9BAC", fontcolor="#193952", penwidth=1.2, style="rounded,filled", fillcolor="#E9F4F2", shape=box];',
           'edge [fontname="Arial", fontsize=10, color="#668096", fontcolor="#344B60", arrowsize=0.7, penwidth=1.15];']
    for n, (label, decision) in nodes.items():
        label = "\n".join(textwrap.wrap(label, width=32, break_long_words=False, break_on_hyphens=False))
        attr = ', shape=diamond, style=filled, fillcolor="#FFF3D8", color="#BDA264"' if decision else ""
        dot.append(f'{q(n)} [label={q(label)}{attr}];')
    for a,b,kind,label in edges:
        attrs=[]
        if kind == "-.->": attrs.append("style=dashed")
        if kind == "---": attrs.append("arrowhead=none")
        if label: attrs.append("label=" + q(label.strip('"')))
        dot.append(f'{q(a)} -> {q(b)} [{", ".join(attrs)}];')
    dot.append("}")
    result = subprocess.run(["dot", "-Tsvg"], input="\n".join(dot), text=True, check=True, capture_output=True).stdout
    # Keep standalone, accessible SVG; remove XML/DOCTYPE and tool comments.
    result = result[result.index("<svg"):]
    result = re.sub(r"<!--.*?-->", "", result, flags=re.S)
    target.write_text(result, encoding="utf-8")

def ordered(group):
    if group == "resources":
        return SPECIAL
    base = ROOT / group
    index = f"{group}/README.md"
    seen=[index]
    for rel in re.findall(r"^\s*- \[[^\]]+\]\(([^)#]+\.md)\)", (ROOT / index).read_text(), flags=re.M):
        name = posixpath.normpath(posixpath.join(group, rel))
        if name.startswith(group + "/") and (ROOT / name).is_file() and name not in seen:
            seen.append(name)
    for p in sorted(base.rglob("*.md")):
        name = p.relative_to(ROOT).as_posix()
        if name not in seen:
            seen.append(name)
    return seen

def document(path, group):
    content=(ROOT / path).read_text(encoding="utf-8")
    title=next((l[2:].strip() for l in content.splitlines() if l.startswith("# ")), path)
    diagrams=[]
    for idx, match in enumerate(BLOCK.finditer(content), 1):
        source=match[1].strip()
        file=re.sub(r"[^a-zA-Z0-9-]", "-", path.removesuffix(".md")) + f"-{idx}.svg"
        dest=SITE / "diagrams" / file
        render_flow(source, dest)
        diagrams.append({"source":source, "file":"site/diagrams/" + file})
    return {"path":path, "title":title, "group":group, "diagrams":diagrams}

def main():
    (SITE / "diagrams").mkdir(exist_ok=True)
    docs=[document("README.md", "home")]
    for key,_,_ in GROUPS:
        docs.extend(document(path,key) for path in ordered(key))
    manifest={"groups":[{"id":key,"title":title,"description":desc} for key,title,desc in GROUPS], "documents":docs}
    (SITE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n",encoding="utf-8")
    print(f"Indexed {len(docs)} documents and {sum(len(d['diagrams']) for d in docs)} diagrams.")
if __name__ == "__main__":
    main()
