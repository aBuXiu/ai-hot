# tests/test_integration.py
import pytest
import os
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

class TestIntegration:
    def test_full_workflow(self):
        """测试完整工作流程"""
        # 这个测试需要真实的API密钥
        # 在CI/CD环境中会跳过
        if not os.getenv("REDFOX_API_KEY"):
            pytest.skip("需要REDFOX_API_KEY环境变量")
        
        from scripts.run_daily_agent import DailyAgentRunner
        
        runner = DailyAgentRunner()
        result = runner.run()
        
        # 验证结果
        assert result is not None
        assert "dailySummary" in result
        assert "topPicks" in result
        
        # 验证文件生成
        assert Path("dist/index.html").exists()
        assert Path("dist/data/latest.json").exists()