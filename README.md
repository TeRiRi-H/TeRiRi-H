<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;weight=600&amp;size=24&amp;duration=3000&amp;pause=1400&amp;color=2F81F7&amp;center=true&amp;vCenter=true&amp;width=620&amp;lines=TeRiRi-H+%2F+AI+Application+Developer;From+questions+to+verifiable+SQL;Building+agents+you+can+inspect" alt="TeRiRi-H / AI Application Developer" />

我开发电商 **AI Agent**，让运营人员用日常语言查数据，展开 SQL 和结果行就能核对金额。

</div>

## 🔭 Focus

- **多轮问数** · 用户追问「那天猫呢？」时，沿用上一轮的日期和指标，只切换渠道。换店时清空旧条件。
- **查询隔离** · 用 `sqlglot` 检查 SQL 语法树，再由服务端按店铺创建只读视图。即使模型漏写 `WHERE`，查询也只看得到当前店铺。
- **检索与语音** · 用 RRF 合并关键词和向量检索结果，回答附上原文出处。用户插话时，取消上一轮播报并丢弃迟到的回复。

## 🧩 Featured Project

### [星帆 · 电商经营 Agent](https://github.com/TeRiRi-H/ecommerce-ops-agent)

> 一家店近 7 天比前 7 天多卖了 3,517 元。哪个渠道贡献最大？

在星帆的模拟数据里，微信小程序成交额最高，却比前 7 天少了 3,859 元。抖音小店多卖了 **6,248 元**，天猫多卖了 1,128 元。三个渠道的变化加起来，正好是 3,517 元。

| 工程问题 | 我的做法 |
| --- | --- |
| 如何核对金额？ | 模型选工具，程序算金额，工作台通过 SSE 展示参数、SQL 和结果行。 |
| 谁能确认补货？ | Agent 只查库存。运营调整数量并提交，主管审批。每次写入都核对单号和版本。 |
| 怎样做回归测试？ | 用独立 SQL 核对工具返回值。在一组固定的模拟数据上，DeepSeek Flash 首次通过了全部 14 道常规取数题。 |

[查看经营概览](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/docs/overview.png) · [阅读工具调用代码](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/src/app/services/tool_agent.py) · [逐题评测记录](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/frontend/src/lib/eval-report.json)

## 🌱 Open Source

- **已合并** · [AgentScope #4591](https://github.com/agentscope-ai/agentscope/pull/4591) / [#4675](https://github.com/agentscope-ai/agentscope/pull/4675)　修复静态 RAG 把工具调用和思考内容送进嵌入模型的问题。消息里没有可检索内容时，直接跳过检索。 重排提示词的占位符在配置时校验，避免运行时才报错。
- **已合并** · [AgentScope #4655](https://github.com/agentscope-ai/agentscope/pull/4655)　实时语音合成跳过空文本和纯空白片段，后续片段仍能正常播报。
- **已合并** · [AgentScope #4730](https://github.com/agentscope-ai/agentscope/pull/4730) / [#4738](https://github.com/agentscope-ai/agentscope/pull/4738)　DashScope 批量语音识别保留供应商请求 ID 和用量，并在拒绝原始 PCM 时提示如何封装为 WAV。
- **已合并** · [AgentScope #4660](https://github.com/agentscope-ai/agentscope/pull/4660)　知识库文档重试支持仍可读取的旧存储桶文件；源文件不可用时返回 409，不再报 500。
- **已合并** · [AgentScope #4650](https://github.com/agentscope-ai/agentscope/pull/4650)　内置 Skill 工具未启用时报告真正提供技能的工具组，让 Agent 知道应启用哪一组，而不是误报 `basic`。
- **已合并** · [DeerFlow #9212](https://github.com/bytedance/deer-flow/pull/9212) / [#9402](https://github.com/bytedance/deer-flow/pull/9402)　让查询预览、表结构检查和统计摘要中的多行文本保持单行显示，不改变原始 SQL 标识符或导出内容。
- **已合并** · [DeerFlow #9573](https://github.com/bytedance/deer-flow/pull/9573)　阻止 JSON 导出静默丢失以带时区时间为键的 DuckDB 映射条目，并补充回归测试。
- **已合并** · [DeerFlow #9614](https://github.com/bytedance/deer-flow/pull/9614)　图表命令在发出请求前校验工具名称，跳过无效项并继续处理同批有效项。
- **已合并** · [DeerFlow #9661](https://github.com/bytedance/deer-flow/pull/9661)　让 GitHub 研究工具的文件树每个条目只占一行，保留原始读取路径。
- **已合并** · [LightRAG #5246](https://github.com/HKUDS/LightRAG/pull/5246) / [#5302](https://github.com/HKUDS/LightRAG/pull/5302)　修复重排服务的错误响应体无法解码时丢失 HTTP 状态码的问题，让原有重试策略仍能区分临时故障和永久错误，并补充回归测试。 自定义重排器返回超量结果时，在记录检索诊断前按 `top_n` 截断。
- **已合并** · [LightRAG #5337](https://github.com/HKUDS/LightRAG/pull/5337) / [#5338](https://github.com/HKUDS/LightRAG/pull/5338) / [#5388](https://github.com/HKUDS/LightRAG/pull/5388) / [#5442](https://github.com/HKUDS/LightRAG/pull/5442)　修复非 UTF-8 输出流下图差异命令丢失 JSON、误报退出码的问题；GraphML 导出保留节点和边文本中的原始换行。图导入、导出和差异比较工具在初始化 SQLite 失败时也会清理临时文件。
- **已合并** · [LightRAG #5482](https://github.com/HKUDS/LightRAG/pull/5482)　默认关系数据导出不再包含 NanoVectorDB 的向量内容，显式请求时仍可导出向量。
- **已合并** · [RAGFlow #23545](https://github.com/infiniflow/ragflow/pull/23545) / [#23607](https://github.com/infiniflow/ragflow/pull/23607)　修正两处 Python SDK 文档示例：补齐检索必填参数，让非流式 Agent 示例正确读取迭代器结果。
- **已合并** · [RAGFlow #23853](https://github.com/infiniflow/ragflow/pull/23853)　Python SDK 列出分块时保留服务端返回的类型，可区分图片和文本分块。
- **已发布** · Dify 官方插件：[#4487](https://github.com/langgenius/dify-official-plugins/pull/4487) 让段落和全文分块模式都能同时清理空白、移除链接与邮箱，随 Parent-child Chunker 0.0.18 发布；[#4455](https://github.com/langgenius/dify-official-plugins/pull/4455) 修复 Regex Extract 缺少输入时仍输出匹配结果的问题，由维护者纳入 [#4479](https://github.com/langgenius/dify-official-plugins/pull/4479)，随 Regex 0.0.13 发布。
- **已发布** · [Dify #4502](https://github.com/langgenius/dify-official-plugins/pull/4502)　修复段落清洗误删 `ï`、`¿` 和 `¾` 等字符的问题，随 [Parent-child Chunker 0.0.19](https://marketplace.dify.ai/plugin/langgenius/parentchild_chunker?language=en-US) 发布；[#4514](https://github.com/langgenius/dify-official-plugins/pull/4514) 清理 URL 时保留 Markdown 图片及其说明和标题，随 [0.0.20](https://marketplace.dify.ai/plugin/langgenius/parentchild_chunker?language=en-US) 发布。
- **已发布** · [Dify #4488](https://github.com/langgenius/dify-official-plugins/pull/4488)　问答插件导入 CSV 时保留前导零、`NA`、`NULL` 和空字段，随 [Q&A Processor 0.0.17](https://marketplace.dify.ai/plugin/langgenius/qa_chunk) 发布；[#4521](https://github.com/langgenius/dify-official-plugins/pull/4521) 支持带 BOM 的 UTF-16/32 CSV 正确解码，随 [0.0.18](https://marketplace.dify.ai/plugin/langgenius/qa_chunk?language=en-US) 发布。
- **已发布** · [Dify #4507](https://github.com/langgenius/dify-official-plugins/pull/4507)　修复 General Chunker 按字符分块时丢失相邻块重叠内容的问题，并补充连续中文和最大重叠的回归测试，随 [General Chunker 0.0.21](https://marketplace.dify.ai/plugin/langgenius/general_chunker?language=en-US) 发布。
- **已发布** · [Dify #4523](https://github.com/langgenius/dify-official-plugins/pull/4523)　横轴标签重复或截断后相同时，折线图仍按原始数据顺序绘制，随 [ChartGenerator 0.0.13](https://marketplace.dify.ai/plugin/langgenius/chart?language=en-US) 发布。
- **已合并** · Dify [#4515](https://github.com/langgenius/dify-official-plugins/pull/4515) / [#4525](https://github.com/langgenius/dify-official-plugins/pull/4525)　JSON Delete 保留递归 JSONPath 查询语义；ECharts 拒绝类别数与数值数不匹配的饼图输入，避免静默丢数据。
- **已合并** · Dify [#4530](https://github.com/langgenius/dify-official-plugins/pull/4530) / [#4547](https://github.com/langgenius/dify-official-plugins/pull/4547) / [#4540](https://github.com/langgenius/dify-official-plugins/pull/4540)　PubMed 保留结构化摘要的各段内容；Scholar Search 保留元数据不完整但有有效链接的论文；Serper 避免为空查询发送请求。
- **已合并** · Dify [#4544](https://github.com/langgenius/dify-official-plugins/pull/4544) / [#4532](https://github.com/langgenius/dify-official-plugins/pull/4532)　天地图查询保留地址与搜索词中的特殊字符；OpenWeather 将 HTTP 错误作为结构化消息返回。
- **已合并** · Dify Docs [#1413](https://github.com/langgenius/dify-docs/pull/1413) / [#1415](https://github.com/langgenius/dify-docs/pull/1415) / [#1421](https://github.com/langgenius/dify-docs/pull/1421)　防止未暂存术语混入提交，修复 Windows 路径兼容及 Markdown 代码围栏匹配等文档校验工具问题。
- **已合并** · [ModelScope ms-swift #10888](https://github.com/modelscope/ms-swift/pull/10888)　修复 Qwen3-Coder 和 Qwen3.5 工具调用参数解析丢失有效缩进、末尾空白和纯空白字符串的问题。
- **已合并** · [ModelScope ms-swift #10893](https://github.com/modelscope/ms-swift/pull/10893) / [#10896](https://github.com/modelscope/ms-swift/pull/10896)　偏好数据转换支持自定义角色字段，缺少 `chosen` 时保留原有答案，显式 `chosen` 仍优先。
- **已合并** · [ModelScope ms-swift #10892](https://github.com/modelscope/ms-swift/pull/10892) / [#10890](https://github.com/modelscope/ms-swift/pull/10890)　增量推理缓存读取跳过损坏的 UTF-8 行、保留有效记录；FSDP 配置缺少必需字段时明确报错，不再静默忽略设置。
- **已合并** · [ModelScope ms-swift #10887](https://github.com/modelscope/ms-swift/pull/10887)　修复 v5 目录迁移后中英文 v4 文档里的失效示例链接。
- **审核通过，未合并** · [DB-GPT #3507](https://github.com/eosphoros-ai/DB-GPT/pull/3507)　让评测指标描述可序列化，并补充回归测试。
- **审核通过，未合并** · [DB-GPT #3498](https://github.com/eosphoros-ai/DB-GPT/pull/3498)　将用户的原始问题传给检索评测指标。
- **审核通过，未合并** · [RAGFlow #23544](https://github.com/infiniflow/ragflow/pull/23544)　让 Python SDK 在上传或更新文档后同步分块方式。
- **待审** · [TEN Framework #2452](https://github.com/TEN-framework/ten-framework/pull/2452)　为语音助手补充回归测试，覆盖 `<think>` 标签被拆到多个流式片段的情况。

## 🛠 Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,nextjs,ts,vue,flutter,mysql,redis,docker,git,linux&amp;perline=11" alt="Python, FastAPI, Next.js, TypeScript, Vue, Flutter, MySQL, Redis, Docker, Git, Linux" />
</p>

**Agent** · LangGraph · LangChain · Pydantic<br>
**Data** · DuckDB · sqlglot · SQLite

## 🐍 Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TeRiRi-H/TeRiRi-H/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/TeRiRi-H/TeRiRi-H/output/github-snake.svg" alt="TeRiRi-H 的 GitHub 贡献日历" />
</picture>
