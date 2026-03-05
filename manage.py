#!/usr/bin/env python3
"""Skill Mate - Manage AI assistant skills"""
import os, sys, re, shutil
from pathlib import Path

def get_skills_dirs():
    dirs = []
    for p in [Path(r'C:\Users\xuefe\AppData\Roaming\LobsterAI\SKILLs'),
              Path(r'C:\Users\xuefe\AppData\Roaming\OpenCLAWD\SKILLs'),
              Path.home()/'skills']:
        if p.exists(): dirs.append({'path': p, 'name': p.parent.name})
    return dirs

def get_skills(skills_dir):
    skills = []
    if not skills_dir.exists(): return skills
    for item in skills_dir.iterdir():
        if item.is_dir() and item.name not in ['skill-creator','skill-mate']:
            name, desc = item.name, "No description"
            if (item/'SKILL.md').exists():
                try:
                    c = (item/'SKILL.md').read_text(encoding='utf-8')
                    if c.startswith('---'):
                        fm = c.split('---')[1]
                        m = re.search(r'^name:\s*(.+)$', fm, re.MULTILINE)
                        if m: name = m.group(1).strip()
                        d = re.search(r'^description:\s*\|?\s*(.+)$', fm, re.MULTILINE)
                        if d: desc = d.group(1).strip()[:60]
                except: pass
            skills.append({'id':item.name, 'name':name, 'desc':desc})
    return skills

def list_skills(platform=None):
    dirs = get_skills_dirs()
    if not dirs: print("\nNo skills directory"); return
    d = dirs[0]
    skills = get_skills(d['path'])
    print(f"\n{'='*50}\nSkill Mate - {d['name']} Skills\n{'='*50}\nTotal: {len(skills)}\n")
    for i,s in enumerate(skills,1): print(f"{i}. {s['name']}\n   {s['desc']}\n")

def delete_skill(skill_id):
    dirs = get_skills_dirs()
    if not dirs: print("\nNo directory"); return
    path = dirs[0]['path']/skill_id
    if skill_id in ['skill-creator','skill-mate']: print("Cannot delete system skill"); return
    if not path.exists(): print("Not found"); return
    if input(f"Delete {skill_id}? (y/n): ").lower()=='y':
        shutil.rmtree(path)
        print("Deleted")

def add_skill(github_url):
    from urllib.parse import urlparse
    import subprocess, tempfile
    dirs = get_skills_dirs()
    if not dirs: print("No directory"); return

    url = github_url.strip()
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
            src = f.parent; break
        if not src or not src.exists(): print("Skill not found"); return
        dest = dirs[0]['path']/src.name
        if dest.exists(): shutil.rmtree(dest)
        shutil.copytree(src, dest)
        print(f"Success! Added: {src.name}")
    finally: shutil.rmtree(tmp, ignore_errors=True)

if __name__=='__main__':
    if len(sys.argv)<2: list_skills()
    else:
        cmd = sys.argv[1].lower()
        if cmd=='list': list_skills()
        elif cmd=='delete' and len(sys.argv)>2: delete_skill(sys.argv[2])
        elif cmd=='add' and len(sys.argv)>2: add_skill(sys.argv[2])
