#!/usr/bin/env python3
"""List all installed skills"""
import re
from pathlib import Path

SKILLS_DIR = Path(r'C:\Users\xuefe\AppData\Roaming\LobsterAI\SKILLs')

def list_skills():
    if not SKILLS_DIR.exists():
        print("Skills directory not found")
        return
    skills = []
    for item in SKILLS_DIR.iterdir():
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
            skills.append({'name':name,'desc':desc})
    print(f"\n{'='*50}\nSkill Mate - Skills ({len(skills)})\n{'='*50}\n")
    for i,s in enumerate(skills,1): print(f"{i}. {s['name']}\n   {s['desc']}\n")

if __name__=='__main__': list_skills()
