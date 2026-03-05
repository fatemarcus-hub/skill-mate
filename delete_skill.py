#!/usr/bin/env python3
"""Delete a skill"""
import sys
import shutil
from pathlib import Path

SKILLS_DIR = Path(r'C:\Users\xuefe\AppData\Roaming\LobsterAI\SKILLs')

def delete_skill(skill_id):
    if len(sys.argv)<2: print("Usage: delete_skill.py <skill_id>"); return
    skill_id = sys.argv[1]
    protected = ['skill-creator','skill-mate']
    if skill_id in protected: print("Cannot delete system skill"); return
    path = SKILLS_DIR/skill_id
    if not path.exists(): print("Skill not found"); return
    confirm = input(f"Delete {skill_id}? (y/n): ")
    if confirm.lower()=='y':
        shutil.rmtree(path)
        print("Deleted")

if __name__=='__main__': delete_skill(None)
