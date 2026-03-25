"""
Cron Task Runner
定时任务执行脚本
"""

import sys
import os
from pathlib import Path

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from run_pipeline import PipelineRunner


def main():
    """定时任务入口"""
    print("=" * 60)
    print("ArXiv Agent Papers - Cron Task")
    print("=" * 60)
    print()
    
    runner = PipelineRunner()
    success = runner.run_full_pipeline()
    
    if success:
        print("\nTask completed successfully!")
        return 0
    else:
        print("\nTask completed with issues.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
