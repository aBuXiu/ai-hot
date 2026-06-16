# tests/test_site_builder.py
import pytest
import tempfile
import shutil
from pathlib import Path
from scripts.site_builder import SiteBuilder

def test_build_site():
    # 使用临时目录避免污染项目
    with tempfile.TemporaryDirectory() as tmpdir:
        dist_dir = Path(tmpdir) / "dist"
        builder = SiteBuilder(dist_dir)
        sample_data = {
            "dailySummary": "测试摘要",
            "topPicks": [],
            "platformInsights": {},
            "contentAngles": "角度",
            "riskNotes": "风险"
        }
        
        builder.build(sample_data)
        
        # 检查文件是否生成
        assert (dist_dir / "index.html").exists()
        assert (dist_dir / "data" / "latest.json").exists()
        assert (dist_dir / "archive").exists()