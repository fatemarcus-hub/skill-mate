#!/usr/bin/env python3
"""Add skill from GitHub"""
import sys
from pathlib import Path
from urllib.parse import urlparse
import subprocess, shutil, tempfile

SKILLS_DIR = Path(r'C:\Users\xuefe\AppData\Roaming\LobsterAI\SKILLs')

def add_skill(url):
    url = url.strip() if (url := sys.argv[1] if len(sys.argv)>1 else '').strip() else None
    if not url: print("Usage: add_skill.py <github_url>"); return
    if not url.startswith('http'): url = 'https://' + url
    p = urlparse(url)
    if 'github.com' not in p.netloc: print("Invalid URL"); return
    parts = p.path.strip('/').split('/')
    if len(parts)<2: print("Invalid format"); return
    owner, repo = parts[0], parts[1].replace('.git','')
    print(f"Cloning {owner}/{repo}...")
    tmp = tempfile.mkdtemp()
    try:
        r = subprocess.run(['git','clone','--depth','1',f"https://github.com/{owner}/{repo}.git",'repo'], cwd=tmp, capture_output=True, text=True)
        if r.returncode!=0: print(f"Error: {r.stderr}"); return
        src = None
        for f in Path(tmp,'repo').rglob('SKILL.md'):
            if 'skill' in str(f).lower(): src = f.parent; break
        if not src: src = next((f.parent for f in Path(tmp,'repo').rglob('SKILL.md')), None)
        if not src or not src.exists(): print("Skill not found"); return
        dest = SKILLS_DIR/src.name
        if dest.exists(): shutil.rmtree(dest)
        shutil.copytree(src, dest)
        print(f"Success! Added: {src.name}")
    finally: shutil.rmtree(tmp, ignore_errors=True)

if __name__=='__main__': add_skill(None)
