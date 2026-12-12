"""Check a folder is safe to expose read-only to an MCP server."""
from pathlib import Path
BLOCKED={".env","id_rsa","credentials.json"}
def check(folder):
    files=[p.name for p in Path(folder).rglob("*") if p.is_file()]
    risky=[f for f in files if f in BLOCKED or f.endswith((".pem",".key"))]
    return {"files":len(files),"risky":risky,"safe":not risky}
if __name__=="__main__":
    print(check("."))
