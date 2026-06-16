# scripts/skill_loader.py
import os
import json
from pathlib import Path

class SkillLoader:
    def __init__(self, skills_dir):
        self.skills_dir = Path(skills_dir)
    
    def load_all(self):
        skills = {}
        for skill_dir in self.skills_dir.iterdir():
            if skill_dir.is_dir():
                skill = self.load(skill_dir.name)
                if skill:
                    skills[skill_dir.name] = skill
        return skills
    
    def load(self, skill_name):
        skill_dir = self.skills_dir / skill_name
        if not skill_dir.exists():
            return None
        
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            return None
        
        # 解析SKILL.md获取配置
        config = self._parse_skill_md(skill_md)
        config["name"] = skill_name
        config["scripts_dir"] = skill_dir / "scripts"
        config["references_dir"] = skill_dir / "references"
        
        return config
    
    def _parse_skill_md(self, skill_md_path):
        # 简单解析SKILL.md获取基本信息
        with open(skill_md_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 提取标题
        lines = content.split('\n')
        title = ""
        for line in lines:
            if line.startswith('# '):
                title = line[2:].strip()
                break
        
        return {
            "title": title,
            "description": f"Skill for {title}",
            "version": "1.0.0"
        }