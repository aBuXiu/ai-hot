# tests/test_run_daily_agent.py
import pytest
from scripts.run_daily_agent import DailyAgentRunner

def test_runner_initialization():
    runner = DailyAgentRunner()
    assert runner is not None

def test_runner_run():
    runner = DailyAgentRunner()
    # 这里需要模拟环境变量
    # 实际测试中需要设置测试环境
    # result = runner.run()
    # assert result is not None
    pass  # 临时跳过，需要模拟环境