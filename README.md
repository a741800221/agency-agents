# Agency Agents 集成系统

## 概述

本系统将 agency-agents 项目中的精选 Agent 集成到 OpenClaw 工作区，提供快速访问和管理能力。

## 目录结构

```
agency-agents/           # 原始项目（只读）
agents/                  # 精选Agent集合
  priority/             # 高优先级Agent
    engineering/         # 工程类
    china/              # 中国市场类
  standard/             # 标准Agent
  archive/              # 暂存Agent
```

## 快速使用

### 查看可用Agent
```
!agents list
!agents search <关键词>
```

### 激活Agent
```
!agents activate <agent-name>
```

### 查看Agent详情
```
!agents info <agent-name>
```

## 优先列表

### 工程类 (P0)
| Agent | 用途 | 触发词 |
|-------|------|--------|
| AI Engineer | ML模型、部署、AI集成 | ai-engineer |
| Frontend Developer | React/Vue/Angular | frontend-dev |
| Backend Architect | API设计、数据库架构 | backend-arch |
| DevOps Automator | CI/CD、自动化 | devops |
| Security Engineer | 安全审计、威胁建模 | security |
| Code Reviewer | PR审查、代码质量 | code-review |

### AI进化配套 (P0)
| Agent | 用途 | 触发词 |
|-------|------|--------|
| Autonomous Optimization Architect | LLM路由、成本优化 | auto-opt |
| AI Data Remediation Engineer | 数据管道、自愈 | data-remedy |
| Threat Detection Engineer | SIEM、威胁狩猎 | threat-detect |

### 中国市场 (P1)
| Agent | 用途 | 触发词 |
|-------|------|--------|
| WeChat Mini Program | 微信小程序 | wechat-mini |
| Xiaohongshu Specialist | 小红书运营 | xiaohongshu |
| Douyin Strategist | 抖音策略 | douyin |
| Feishu Integration | 飞书集成 | feishu |
| WeChat Official Account | 微信公众号 | wechat-oa |
| Bilibili Content | B站内容 | bilibili |

### 设计与创意 (P2)
| Agent | 用途 | 触发词 |
|-------|------|--------|
| UI Designer | 界面设计 | ui-design |
| Image Prompt Engineer | AI图像提示 | image-prompt |

## 配置

Agent配置文件位于 `config/agents.yaml`

## 更新

```bash
# 同步原始项目更新
./scripts/sync.sh
```
