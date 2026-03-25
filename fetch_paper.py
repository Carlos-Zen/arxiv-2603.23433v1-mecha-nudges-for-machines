"""
arXiv Agent Papers Fetcher
自动获取arXiv最新Agent相关论文
"""

import requests
import xml.etree.ElementTree as ET
import json
import os
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import feedparser

class ArxivPaperFetcher:
    """arXiv论文获取器"""
    
    ARXIV_API_URL = "http://export.arxiv.org/api/query"
    
    def __init__(self, config_path: str = "project_config.json"):
        self.config = self._load_config(config_path)
        self.implemented_papers = self.config.get("implemented_papers", [])
        
    def _load_config(self, path: str) -> Dict:
        """加载配置文件"""
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_config(self, path: str = "project_config.json"):
        """保存配置文件"""
        self.config["implemented_papers"] = self.implemented_papers
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def build_search_query(self) -> str:
        """构建搜索查询"""
        keywords = self.config.get("search_keywords", ["agent"])
        # 构建OR查询
        keyword_query = " OR ".join([f'"{kw}"' for kw in keywords])
        
        # 添加类别限制
        categories = self.config.get("categories", ["cs.AI"])
        cat_query = " OR ".join([f"cat:{cat}" for cat in categories])
        
        return f"({keyword_query}) AND ({cat_query})"
    
    def fetch_latest_papers(self, max_results: int = 10) -> List[Dict]:
        """
        获取最新论文
        
        Args:
            max_results: 最大返回结果数
            
        Returns:
            论文列表
        """
        query = self.build_search_query()
        
        # 计算时间范围（最近7天）
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        params = {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending"
        }
        
        try:
            response = requests.get(self.ARXIV_API_URL, params=params, timeout=30)
            response.raise_for_status()
            
            # 解析Atom feed
            feed = feedparser.parse(response.content)
            
            papers = []
            for entry in feed.entries:
                paper = self._parse_entry(entry)
                if paper and not self._is_implemented(paper["arxiv_id"]):
                    papers.append(paper)
            
            return papers
            
        except Exception as e:
            print(f"Error fetching papers: {e}")
            return []
    
    def _parse_entry(self, entry) -> Optional[Dict]:
        """解析feed entry"""
        try:
            # 提取arXiv ID
            arxiv_id = entry.id.split('/abs/')[-1] if '/abs/' in entry.id else entry.id
            
            # 提取PDF链接
            pdf_url = ""
            for link in entry.links:
                if link.get('type') == 'application/pdf':
                    pdf_url = link.href
                    break
            
            # 提取分类
            categories = [tag.term for tag in entry.tags] if hasattr(entry, 'tags') else []
            
            return {
                "arxiv_id": arxiv_id,
                "title": entry.title,
                "authors": [author.name for author in entry.authors] if hasattr(entry, 'authors') else [],
                "summary": entry.summary,
                "published": entry.published,
                "updated": entry.get('updated', entry.published),
                "pdf_url": pdf_url,
                "categories": categories,
                "primary_category": categories[0] if categories else ""
            }
        except Exception as e:
            print(f"Error parsing entry: {e}")
            return None
    
    def _is_implemented(self, arxiv_id: str) -> bool:
        """检查论文是否已实现"""
        return any(p.get("arxiv_id") == arxiv_id for p in self.implemented_papers)
    
    def mark_as_implemented(self, paper: Dict, implementation_path: str):
        """标记论文为已实现"""
        paper_info = {
            "arxiv_id": paper["arxiv_id"],
            "title": paper["title"],
            "implemented_at": datetime.now().isoformat(),
            "implementation_path": implementation_path
        }
        self.implemented_papers.append(paper_info)
        self._save_config()
    
    def get_paper_by_id(self, arxiv_id: str) -> Optional[Dict]:
        """根据ID获取论文详情"""
        url = f"http://export.arxiv.org/api/query?id_list={arxiv_id}"
        
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            feed = feedparser.parse(response.content)
            if feed.entries:
                return self._parse_entry(feed.entries[0])
            return None
        except Exception as e:
            print(f"Error fetching paper {arxiv_id}: {e}")
            return None
    
    def download_pdf(self, paper: Dict, output_dir: str = "papers") -> str:
        """下载论文PDF"""
        if not paper.get("pdf_url"):
            print(f"No PDF URL for paper {paper['arxiv_id']}")
            return ""
        
        os.makedirs(output_dir, exist_ok=True)
        
        safe_title = re.sub(r'[^\w\s-]', '', paper['title'])[:50]
        filename = f"{paper['arxiv_id'].replace('/', '_')}_{safe_title}.pdf"
        filepath = os.path.join(output_dir, filename)
        
        try:
            response = requests.get(paper["pdf_url"], timeout=60)
            response.raise_for_status()
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"Downloaded: {filepath}")
            return filepath
        except Exception as e:
            print(f"Error downloading PDF: {e}")
            return ""


def main():
    """主函数"""
    fetcher = ArxivPaperFetcher()
    
    print("Fetching latest agent papers from arXiv...")
    papers = fetcher.fetch_latest_papers(max_results=5)
    
    if not papers:
        print("No new papers found.")
        return
    
    print(f"\nFound {len(papers)} new papers:\n")
    
    for i, paper in enumerate(papers, 1):
        print(f"{i}. {paper['title']}")
        print(f"   ID: {paper['arxiv_id']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Categories: {', '.join(paper['categories'])}")
        print(f"   Published: {paper['published']}")
        print()
    
    # 保存到JSON文件供后续处理
    output_file = "latest_papers.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
    
    print(f"Papers saved to {output_file}")
    
    return papers


if __name__ == "__main__":
    main()
