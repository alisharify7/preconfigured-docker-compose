#!/usr/bin/env python3
"""Build the Pages search index from the Compose files in this repository."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/alisharify7/preconfigured-docker-compose/blob/main/"
NAMES = {
    "ai": "AI",
    "ci-cd": "CI/CD",
    "dev-tools": "Developer tools",
    "redis-redisUI": "Redis + Redis UI",
    "postgres-pgadmin": "PostgreSQL + pgAdmin",
    "nginx-proxy-manager": "NGINX Proxy Manager",
    "uptimeKUMA": "Uptime Kuma",
    "n8n": "n8n",
    "sqlserver": "SQL Server",
    "meilisearch": "Meilisearch",
    "elitist-search": "Elitist Search",
}


def title(value):
    return NAMES.get(value, value.replace("-", " ").replace("_", " ").title())


entries = []
for path in sorted(ROOT.rglob("docker-compose.y*ml")):
    parts = path.relative_to(ROOT).parts
    if len(parts) < 3:
        continue
    relative = path.relative_to(ROOT).as_posix()
    service = parts[1]
    variant = path.stem.removeprefix("docker-compose").strip(".-")
    name = title(service) + (f" ({variant})" if variant else "")
    entries.append({
        "name": name,
        "category": title(parts[0]),
        "path": relative,
        "url": BASE + relative,
    })

output = ROOT / "docs" / "catalog.json"
output.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {len(entries)} Compose files to {output.relative_to(ROOT)}")
