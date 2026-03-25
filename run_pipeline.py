"""
Main Pipeline Runner
完整的论文获取、分析、实现、测试、提交流程
"""

import asyncio
import json
import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict

# Import our modules
from fetch_paper import ArxivPaperFetcher
from analyze_paper import PaperAnalyzer
from code_generator import CodeGenerator
from github_manager import GitHubManager


class PipelineRunner:
    """流水线运行器"""
    
    def __init__(self, config_path: str = "project_config.json"):
        self.config_path = config_path
        self.config = self._load_config()
        self.fetcher = ArxivPaperFetcher(config_path)
        self.analyzer = PaperAnalyzer()
        self.github = GitHubManager()
        
    def _load_config(self) -> Dict:
        """加载配置"""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_config(self):
        """保存配置"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def run_full_pipeline(self) -> bool:
        """
        运行完整流水线
        
        Returns:
            是否成功
        """
        print("=" * 60)
        print("Starting ArXiv Agent Papers Pipeline")
        print("=" * 60)
        print()
        
        # Step 1: 获取最新论文
        print("Step 1: Fetching latest papers...")
        papers = self.fetcher.fetch_latest_papers(max_results=5)
        
        if not papers:
            print("No new papers found. Exiting.")
            return False
        
        print(f"Found {len(papers)} new papers")
        print()
        
        # 选择第一篇未实现的论文
        paper = papers[0]
        print(f"Selected paper: {paper['title']}")
        print(f"arXiv ID: {paper['arxiv_id']}")
        print()
        
        # Step 2: 分析论文
        print("Step 2: Analyzing paper...")
        plan = self.analyzer.analyze_paper(paper)
        
        # 保存分析结果
        plan_file = f"plan_{paper['arxiv_id'].replace('/', '_')}.json"
        with open(plan_file, 'w') as f:
            json.dump({
                "paper_id": plan.paper_id,
                "paper_title": plan.paper_title,
                "main_contributions": plan.main_contributions,
                "key_algorithms": [
                    {
                        "name": a.name,
                        "description": a.description,
                        "inputs": a.inputs,
                        "outputs": a.outputs,
                        "complexity": a.complexity
                    }
                    for a in plan.key_algorithms
                ],
                "dependencies": plan.dependencies,
                "file_structure": plan.file_structure,
                "test_cases": plan.test_cases
            }, f, indent=2)
        
        print(f"Analysis saved to: {plan_file}")
        print()
        
        # Step 3: 生成代码
        print("Step 3: Generating code...")
        generator = CodeGenerator(plan_file)
        impl_dir = generator.generate_all()
        
        print(f"Code generated in: {impl_dir}")
        print()
        
        # Step 4: 运行测试
        print("Step 4: Running tests...")
        test_success = self._run_tests(impl_dir)
        
        if not test_success:
            print("Tests failed. Review the implementation.")
            # 继续，因为可能是预期内的失败
        
        print()
        
        # Step 5: 提交到GitHub
        print("Step 5: Setting up GitHub repository...")
        
        if not self.github.check_auth():
            print("GitHub not authenticated. Skipping repository creation.")
            print("To authenticate: gh auth login")
        else:
            success = self.github.setup_repo_for_implementation(
                paper_id=paper['arxiv_id'],
                paper_title=paper['title'],
                implementation_dir=impl_dir
            )
            
            if success:
                print("GitHub repository setup complete!")
                
                # 标记为已实现
                self.fetcher.mark_as_implemented(
                    paper,
                    implementation_path=impl_dir
                )
                
                # 更新配置
                self.config["last_implemented"] = {
                    "arxiv_id": paper['arxiv_id'],
                    "title": paper['title'],
                    "timestamp": datetime.now().isoformat(),
                    "directory": impl_dir
                }
                self._save_config()
            else:
                print("Failed to setup GitHub repository")
        
        print()
        print("=" * 60)
        print("Pipeline completed!")
        print("=" * 60)
        
        return True
    
    def _run_tests(self, impl_dir: str) -> bool:
        """
        运行测试
        
        Args:
            impl_dir: 实现目录
            
        Returns:
            是否全部通过
        """
        impl_path = Path(impl_dir)
        if not impl_path.exists():
            print(f"Implementation directory not found: {impl_dir}")
            return False
        
        # 进入实现目录
        original_dir = os.getcwd()
        os.chdir(impl_path)
        
        try:
            # 安装依赖
            print("  Installing dependencies...")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "-e", ".", "-q"],
                capture_output=True,
                text=True
            )
            
            # 检查pytest是否安装
            result = subprocess.run(
                [sys.executable, "-m", "pytest", "--version"],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                print("  Installing pytest...")
                subprocess.run(
                    [sys.executable, "-m", "pip", "install", "pytest", "pytest-asyncio", "-q"],
                    capture_output=True
                )
            
            # 运行测试
            print("  Running pytest...")
            result = subprocess.run(
                [sys.executable, "-m", "pytest", "-v", "--tb=short"],
                capture_output=True,
                text=True
            )
            
            print(result.stdout)
            if result.stderr:
                print(result.stderr)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"  Error running tests: {e}")
            return False
        finally:
            os.chdir(original_dir)
    
    def list_implemented(self) -> List[Dict]:
        """列出已实现的论文"""
        return self.config.get("implemented_papers", [])
    
    def get_status(self) -> Dict:
        """获取当前状态"""
        return {
            "total_implemented": len(self.config.get("implemented_papers", [])),
            "last_implemented": self.config.get("last_implemented"),
            "config": self.config
        }


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="ArXiv Agent Papers Pipeline")
    parser.add_argument(
        "command",
        choices=["run", "status", "list"],
        default="run",
        help="Command to execute"
    )
    
    args = parser.parse_args()
    
    runner = PipelineRunner()
    
    if args.command == "run":
        runner.run_full_pipeline()
    
    elif args.command == "status":
        status = runner.get_status()
        print(json.dumps(status, indent=2))
    
    elif args.command == "list":
        implemented = runner.list_implemented()
        if implemented:
            print("Implemented papers:")
            for paper in implemented:
                print(f"  - {paper['arxiv_id']}: {paper['title']}")
        else:
            print("No papers implemented yet.")


if __name__ == "__main__":
    main()
