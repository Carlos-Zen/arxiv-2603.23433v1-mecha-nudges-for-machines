"""
GitHub Repository Manager
管理GitHub仓库的创建、提交和PR
"""

import subprocess
import json
import os
from typing import Optional, List, Dict
from pathlib import Path


class GitHubManager:
    """GitHub管理器"""
    
    def __init__(self, repo_name: Optional[str] = None, username: Optional[str] = None):
        self.repo_name = repo_name
        self.username = username
        self.base_dir = Path.cwd()
        
    def check_auth(self) -> bool:
        """检查GitHub认证状态"""
        try:
            result = subprocess.run(
                ["gh", "auth", "status"],
                capture_output=True,
                text=True,
                check=True
            )
            print("GitHub authentication: OK")
            return True
        except subprocess.CalledProcessError:
            print("GitHub not authenticated. Please run: gh auth login")
            return False
        except FileNotFoundError:
            print("GitHub CLI (gh) not found. Please install it.")
            return False
    
    def get_username(self) -> Optional[str]:
        """获取GitHub用户名"""
        try:
            result = subprocess.run(
                ["gh", "api", "user", "-q", ".login"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return None
    
    def create_repo(
        self,
        name: str,
        description: str = "",
        private: bool = False,
        add_readme: bool = False
    ) -> bool:
        """
        创建GitHub仓库
        
        Args:
            name: 仓库名称
            description: 仓库描述
            private: 是否私有
            add_readme: 是否添加README
            
        Returns:
            是否成功
        """
        visibility = "--private" if private else "--public"
        readme_flag = "--add-readme" if add_readme else ""
        
        cmd = [
            "gh", "repo", "create",
            name,
            visibility,
            "--description", description
        ]
        
        if readme_flag:
            cmd.append(readme_flag)
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            print(f"Repository created: {result.stdout}")
            self.repo_name = name
            return True
        except subprocess.CalledProcessError as e:
            print(f"Failed to create repository: {e.stderr}")
            return False
    
    def init_local_repo(self, path: Optional[str] = None):
        """初始化本地git仓库"""
        target_dir = Path(path) if path else self.base_dir
        
        try:
            # 进入目标目录
            os.chdir(target_dir)
            
            # 初始化git
            subprocess.run(["git", "init"], check=True, capture_output=True)
            print(f"Initialized git repository in {target_dir}")
            
            # 配置git（如果未配置）
            self._configure_git()
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"Failed to initialize git: {e}")
            return False
    
    def _configure_git(self):
        """配置git用户"""
        try:
            # 检查是否已配置
            result = subprocess.run(
                ["git", "config", "user.name"],
                capture_output=True,
                text=True
            )
            if not result.stdout.strip():
                subprocess.run(
                    ["git", "config", "user.name", "ArXiv Agent Bot"],
                    check=True
                )
            
            result = subprocess.run(
                ["git", "config", "user.email"],
                capture_output=True,
                text=True
            )
            if not result.stdout.strip():
                subprocess.run(
                    ["git", "config", "user.email", "bot@arxiv-agent.dev"],
                    check=True
                )
        except subprocess.CalledProcessError:
            pass
    
    def add_remote(self, repo_url: str):
        """添加远程仓库"""
        try:
            # 检查是否已有origin
            result = subprocess.run(
                ["git", "remote", "get-url", "origin"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                # 更新现有origin
                subprocess.run(
                    ["git", "remote", "set-url", "origin", repo_url],
                    check=True
                )
            else:
                # 添加新origin
                subprocess.run(
                    ["git", "remote", "add", "origin", repo_url],
                    check=True
                )
            print(f"Remote added: {repo_url}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Failed to add remote: {e}")
            return False
    
    def commit_and_push(
        self,
        message: str,
        branch: str = "main",
        files: Optional[List[str]] = None
    ) -> bool:
        """
        提交并推送更改
        
        Args:
            message: 提交信息
            branch: 分支名
            files: 要提交的文件列表，None表示所有文件
            
        Returns:
            是否成功
        """
        try:
            # 添加文件
            if files:
                for file in files:
                    subprocess.run(["git", "add", file], check=True)
            else:
                subprocess.run(["git", "add", "."], check=True)
            
            # 检查是否有更改要提交
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                capture_output=True,
                text=True
            )
            
            if not result.stdout.strip():
                print("No changes to commit")
                return True
            
            # 提交
            subprocess.run(
                ["git", "commit", "-m", message],
                check=True
            )
            print(f"Committed: {message}")
            
            # 推送
            subprocess.run(
                ["git", "push", "-u", "origin", branch],
                check=True
            )
            print(f"Pushed to {branch}")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Failed to commit/push: {e}")
            return False
    
    def create_pr(
        self,
        title: str,
        body: str = "",
        base: str = "main",
        head: Optional[str] = None
    ) -> Optional[str]:
        """
        创建Pull Request
        
        Args:
            title: PR标题
            body: PR描述
            base: 目标分支
            head: 源分支，None表示当前分支
            
        Returns:
            PR URL
        """
        try:
            cmd = [
                "gh", "pr", "create",
                "--title", title,
                "--body", body,
                "--base", base
            ]
            
            if head:
                cmd.extend(["--head", head])
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )
            
            pr_url = result.stdout.strip()
            print(f"PR created: {pr_url}")
            return pr_url
            
        except subprocess.CalledProcessError as e:
            print(f"Failed to create PR: {e.stderr}")
            return None
    
    def setup_repo_for_implementation(
        self,
        paper_id: str,
        paper_title: str,
        implementation_dir: str
    ) -> bool:
        """
        为论文实现设置仓库
        
        Args:
            paper_id: arXiv论文ID
            paper_title: 论文标题
            implementation_dir: 实现代码目录
            
        Returns:
            是否成功
        """
        # 生成仓库名称
        safe_title = self._sanitize_repo_name(paper_title)
        repo_name = f"arxiv-{paper_id.replace('/', '-')}-{safe_title}"
        
        print(f"Setting up repository: {repo_name}")
        
        # 检查认证
        if not self.check_auth():
            return False
        
        # 获取用户名
        if not self.username:
            self.username = self.get_username()
        
        # 创建GitHub仓库
        if not self.create_repo(
            name=repo_name,
            description=f"Implementation of: {paper_title}",
            private=False
        ):
            # 仓库可能已存在，继续
            print("Repository may already exist, continuing...")
        
        # 进入实现目录
        impl_path = Path(implementation_dir)
        if not impl_path.exists():
            print(f"Implementation directory not found: {implementation_dir}")
            return False
        
        os.chdir(impl_path)
        
        # 初始化本地仓库
        self.init_local_repo()
        
        # 添加远程
        if self.username:
            repo_url = f"https://github.com/{self.username}/{repo_name}.git"
            self.add_remote(repo_url)
        
        # 创建.gitignore
        self._create_gitignore()
        
        # 提交初始代码
        self.commit_and_push(
            message=f"feat: initial implementation of {paper_id}",
            branch="main"
        )
        
        print(f"Repository setup complete: {repo_name}")
        return True
    
    def _sanitize_repo_name(self, title: str) -> str:
        """生成安全的仓库名称"""
        # 取前30个字符，只保留字母数字和连字符
        import re
        safe = re.sub(r'[^\w\s-]', '', title[:40])
        safe = re.sub(r'[-\s]+', '-', safe)
        return safe.lower().strip('-')
    
    def _create_gitignore(self):
        """创建.gitignore文件"""
        gitignore_content = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.coverage
.pytest_cache/
htmlcov/
.tox/

# OS
.DS_Store
Thumbs.db

# Project specific
*.log
.env
.env.local
'''
        
        with open(".gitignore", 'w') as f:
            f.write(gitignore_content)
        
        print("Created .gitignore")


def main():
    """主函数"""
    import sys
    
    manager = GitHubManager()
    
    # 检查认证
    if not manager.check_auth():
        print("Please authenticate with GitHub first:")
        print("  gh auth login")
        return
    
    # 获取用户名
    username = manager.get_username()
    print(f"GitHub username: {username}")
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python github_manager.py setup <paper_id> <paper_title> <impl_dir>")
        print("  python github_manager.py commit <message> [branch]")
        return
    
    command = sys.argv[1]
    
    if command == "setup" and len(sys.argv) >= 5:
        paper_id = sys.argv[2]
        paper_title = sys.argv[3]
        impl_dir = sys.argv[4]
        manager.setup_repo_for_implementation(paper_id, paper_title, impl_dir)
    
    elif command == "commit" and len(sys.argv) >= 3:
        message = sys.argv[2]
        branch = sys.argv[3] if len(sys.argv) > 3 else "main"
        manager.commit_and_push(message, branch)
    
    else:
        print("Unknown command or missing arguments")


if __name__ == "__main__":
    main()
