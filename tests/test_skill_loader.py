# tests/test_skill_loader.py
import pytest
from pathlib import Path
from scripts.skill_loader import SkillLoader

def test_load_skill():
    skills_dir = Path(__file__).parent.parent / "skills"
    loader = SkillLoader(skills_dir)
    skills = loader.load_all()
    assert len(skills) == 3
    assert "douyin-search" in skills
    assert "xiaohongshu-weeklytop" in skills
    assert "wechat-10w-hot" in skills

def test_load_single_skill():
    skills_dir = Path(__file__).parent.parent / "skills"
    loader = SkillLoader(skills_dir)
    skill = loader.load("douyin-search")
    assert skill is not None
    assert "name" in skill
    assert "scripts_dir" in skill