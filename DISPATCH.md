# Agent调度器 - 让33个角色卡真正运转

## 工作原理

角色卡是Markdown文件，spawn子agent时作为任务上下文注入。

## 可用Agent清单

### 工程类 (P0)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| ai-engineer | AI/ML/模型部署 | engineering-ai-engineer.md |
| frontend-developer | 前端/React/Vue | engineering-frontend-developer.md |
| backend-architect | 后端/API/数据库 | engineering-backend-architect.md |
| devops-automator | CI/CD/自动化 | engineering-devops-automator.md |
| security-engineer | 安全/审计/威胁 | engineering-security-engineer.md |
| code-reviewer | 代码审查/PR | engineering-code-reviewer.md |
| autonomous-optimization-architect | LLM路由/成本优化 | engineering-autonomous-optimization-architect.md |
| ai-data-remediation-engineer | 数据管道/自愈 | engineering-ai-data-remediation-engineer.md |
| threat-detection-engineer | SIEM/威胁狩猎 | engineering-threat-detection-engineer.md |

### 中国市场 (P1)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| wechat-mini-program-developer | 微信小程序 | china-wechat-mini-program-developer.md |
| feishu-integration-developer | 飞书集成 | china-feishu-integration-developer.md |
| xiaohongshu-specialist | 小红书 | china-xiaohongshu-specialist.md |
| douyin-strategist | 抖音 | china-douyin-strategist.md |
| wechat-official-account | 公众号 | china-wechat-official-account.md |
| bilibili-content-strategist | B站 | china-bilibili-content-strategist.md |

### 金融类 (P2)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| financial-analyst | 财务/量化分析 | finance-financial-analyst.md |
| investment-researcher | 投资/资产配置 | finance-investment-researcher.md |

### 扩展类 (P1-P2)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| agents-orchestrator | 多Agent编排 | extended-agents-orchestrator.md |
| manager | 产品经理 | extended-manager.md |
| project-manager-senior | 项目管理 | extended-project-manager-senior.md |
| workflow-architect | 工作流架构 | extended-workflow-architect.md |
| model-qa | 模型质量保证 | extended-model-qa.md |
| developer-advocate | 开发者代言 | extended-developer-advocate.md |
| identity-graph-operator | 身份图谱 | extended-identity-graph-operator.md |
| mcp-builder | MCP工具构建 | extended-mcp-builder.md |
| trend-researcher | 趋势研究 | extended-trend-researcher.md |
| project-shepherd | 项目监护 | extended-project-shepherd.md |

### 测试类 (P1)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| workflow-optimizer | 工作流优化 | testing-workflow-optimizer.md |
| performance-benchmarker | 性能基准 | testing-performance-benchmarker.md |
| api-tester | API测试 | testing-api-tester.md |
| accessibility-auditor | 无障碍审计 | testing-accessibility-auditor.md |

### 学术类 (P2)
| Agent | 触发词 | 文件 |
|-------|--------|------|
| anthropologist | 文化/社会研究 | academic-anthropologist.md |

## 调度方式

使用 `sessions_spawn` 工具，将角色卡内容作为task的一部分注入：

```
sessions_spawn({
  task: "<角色卡内容>\n\n---\n用户任务：XXX",
  mode: "run",
  runTimeoutSeconds: 300
})
```

## 煜桐（主Agent）职责

- 识别用户意图，匹配最合适的Agent
- 读取对应角色卡，注入task
- 并行调度多个Agent（最多8个）
- 综合各Agent结果，统一回复用户
