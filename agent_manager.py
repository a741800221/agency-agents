#!/usr/bin/env python3
"""
Agency Agents 管理器
快速搜索、激活、查看Agent
"""

import os
import sys
import json
from pathlib import Path

# 配置路径
AGENTS_DIR = Path(r"C:\Users\吴\.openclaw\.openclaw\workspace\agents")
PRIORITY_DIR = AGENTS_DIR / "priority"
EXTENDED_DIR = AGENTS_DIR / "extended"
TESTING_DIR = AGENTS_DIR / "testing"
ACADEMIC_DIR = AGENTS_DIR / "academic"
CHINA_DIR = PRIORITY_DIR / "china"
ENGINEERING_DIR = PRIORITY_DIR / "engineering"
FINANCE_DIR = PRIORITY_DIR / "finance"


class AgentManager:
    """Agent管理器"""
    
    def __init__(self):
        self.agents = {}
        self.load_agents()
    
    def load_agents(self):
        """加载所有Agent"""
        # 扫描Agent
        for category, dir_path in [
            ("engineering", ENGINEERING_DIR),
            ("china", CHINA_DIR),
            ("finance", FINANCE_DIR),
            ("extended", EXTENDED_DIR),
            ("testing", TESTING_DIR),
            ("academic", ACADEMIC_DIR)
        ]:
            if dir_path.exists():
                for file in dir_path.glob("*.md"):
                    agent_name = file.stem.replace("engineering-", "").replace("marketing-", "").replace("finance-", "").replace("project-management-", "").replace("specialized-", "").replace("product-", "").replace("testing-", "").replace("academic-", "")
                    self.agents[agent_name] = {
                        "name": agent_name,
                        "file": str(file),
                        "category": category,
                        "priority": "high"
                    }
    
    def list_agents(self, category=None):
        """列出Agent"""
        print("\n" + "="*60)
        print(" 可用Agent列表")
        print("="*60)
        
        categories = {}
        for name, info in self.agents.items():
            cat = info["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(name)
        
        for cat, agents in categories.items():
            print(f"\n【{cat.upper()}】")
            for agent in sorted(agents):
                print(f"  - {agent}")
        
        print("\n" + "="*60)
        print(f" 总计: {len(self.agents)} 个Agent")
        print("="*60)
    
    def search(self, keyword):
        """搜索Agent"""
        keyword = keyword.lower()
        results = []
        
        for name, info in self.agents.items():
            if keyword in name.lower():
                results.append(info)
        
        if results:
            print(f"\n找到 {len(results)} 个匹配的Agent:")
            for r in results:
                print(f"  [{r['category']}] {r['name']}")
        else:
            print(f"\n没有找到包含 '{keyword}' 的Agent")
    
    def info(self, agent_name):
        """查看Agent详情"""
        # 尝试匹配
        matched = None
        for name, info in self.agents.items():
            if agent_name.lower() in name.lower():
                matched = info
                break
        
        if not matched:
            print(f"Agent '{agent_name}' 不存在")
            return
        
        file_path = Path(matched["file"])
        if file_path.exists():
            print(f"\n{'='*60}")
            print(f" Agent: {matched['name']}")
            print(f" 分类: {matched['category']}")
            print(f" 优先级: {matched['priority']}")
            print(f" 文件: {matched['file']}")
            print(f"{'='*60}\n")
            
            # 显示前50行内容预览
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()[:50]
                print("内容预览:")
                print("-"*40)
                for line in lines:
                    try:
                        print(line.rstrip())
                    except UnicodeEncodeError:
                        # 处理特殊字符的显示问题
                        clean_line = line.encode('gbk', 'ignore').decode('gbk').rstrip()
                        print(clean_line)
                if len(lines) < sum(1 for _ in open(file_path, encoding='utf-8')):
                    print("... (更多内容见原文件)")
        else:
            print(f"文件不存在: {matched['file']}")
    
    def activate(self, agent_name):
        """激活Agent - 显示使用说明"""
        matched = None
        for name, info in self.agents.items():
            if agent_name.lower() in name.lower():
                matched = info
                break
        
        if not matched:
            print(f"Agent '{agent_name}' 不存在")
            print("\n使用 !agents list 查看所有可用Agent")
            return
        
        print(f"\n✓ 已选择Agent: {matched['name']}")
        print(f"  分类: {matched['category']}")
        print(f"\n要激活此Agent，请在对话中发送:")
        print(f"  【激活{matched['name']}】")
        print(f"\n或复制文件内容到你的提示词中:")
        print(f"  {matched['file']}")


def main():
    if len(sys.argv) < 2:
        print("Agency Agents 管理器")
        print("用法:")
        print("  python agent_manager.py list              # 列出所有Agent")
        print("  python agent_manager.py search <关键词>   # 搜索Agent")
        print("  python agent_manager.py info <Agent名>    # 查看详情")
        print("  python agent_manager.py activate <Agent名> # 激活Agent")
        return
    
    cmd = sys.argv[1].lower()
    manager = AgentManager()
    
    if cmd == "list":
        manager.list_agents()
    elif cmd == "search" and len(sys.argv) >= 3:
        manager.search(sys.argv[2])
    elif cmd == "info" and len(sys.argv) >= 3:
        manager.info(sys.argv[2])
    elif cmd == "activate" and len(sys.argv) >= 3:
        manager.activate(sys.argv[2])
    else:
        print(f"未知命令: {cmd}")


if __name__ == "__main__":
    main()