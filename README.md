<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;weight=600&amp;size=24&amp;duration=3000&amp;pause=1600&amp;color=2F81F7&amp;center=true&amp;vCenter=true&amp;width=620&amp;lines=TeRiRi-H+%2F+AI+Application+Developer;Building+tools+for+AI+agents;Contributing+to+Dify+plugins" alt="TeRiRi-H / AI Application Developer" />
</p>

我专注于 **AI 应用与 Agent 开发**，是 **[Dify 官方插件](https://github.com/langgenius/dify-official-plugins)的主要开源贡献者之一**，主要关注工具调用、知识检索与 Agent 执行可靠性。

我的两个项目都从一个具体问题开始。用 [星帆](https://github.com/TeRiRi-H/ecommerce-ops-agent) 查哪些商品需要补货，用 [Meet](https://github.com/TeRiRi-H/meet) 和朋友商量去哪儿吃饭。

## 🔧 Open Source

<!-- profile-stats:start -->

<a href="https://github.com/langgenius/dify-official-plugins/pulls?q=is%3Apr+is%3Amerged+author%3ATeRiRi-H">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/dify-mobile.svg" />
    <img src="assets/dify.svg" width="100%" alt="截至 2026-12-30，9 个上游仓库合并了我的 76 个 PR。Dify 官方插件近 30 天按提交数统计，第 1 名，历史最佳 #1" />
  </picture>
</a>

### [Dify Official Plugins](https://github.com/langgenius/dify-official-plugins)

2026-12-01 至 2026-12-30（UTC），我在 Dify 官方插件仓库的 [main 分支](https://github.com/langgenius/dify-official-plugins/commits/main/?since=2026-12-01&until=2026-12-30) 有 **34 次提交**，在 45 位贡献者中排名 **第 1 名**。同期合并了 [我的 34 个插件 PR](https://github.com/langgenius/dify-official-plugins/pulls?q=is%3Apr+is%3Amerged+author%3ATeRiRi-H+merged%3A2026-12-01..2026-12-30)。

[**历史最佳 #1**](https://github.com/TeRiRi-H/TeRiRi-H/tree/37f06b27f4292a18b5d23e86032b4f8e6dd0683c#-open-source) · 2026-11-26 至 2026-12-25，按 30 天内的提交数统计。

截至 2026-12-30，Dify 的三个仓库共合并了我的 **46 个 PR**，其中官方插件 34 个、文档仓库 11 个、主仓库 1 个。

<!-- profile-stats:end -->

<table width="100%">
<tr>
<td width="50%" valign="top">
<strong>文档分块与清洗</strong><br><br>
我用原文切片修复了连续分块时重叠内容丢失的问题，也让清洗工具在删除网址时保留 Markdown 图片。<br><br>
<a href="https://github.com/langgenius/dify-official-plugins/pull/4507">#4507</a> · <a href="https://github.com/langgenius/dify-official-plugins/pull/4514">#4514</a>
</td>
<td width="50%" valign="top">
<strong>学术检索与引用</strong><br><br>
我让 PubMed 按原文顺序保留摘要各段，Scholar 保留字段不全但有标题和链接的论文，Crossref 按用户设置的检索数量分页。<br><br>
<a href="https://github.com/langgenius/dify-official-plugins/pull/4530">#4530</a> · <a href="https://github.com/langgenius/dify-official-plugins/pull/4547">#4547</a> · <a href="https://github.com/langgenius/dify-official-plugins/pull/4556">#4556</a>
</td>
</tr>
</table>

<details>
<summary>更多 Dify 贡献 · 数据导入、图表、工具调用与文档</summary>

- **问答导入** · 保留 CSV 里的前导零、`NA` 和空字段，支持带字节序标记的 UTF-16/32 文件。[#4488](https://github.com/langgenius/dify-official-plugins/pull/4488) · [#4521](https://github.com/langgenius/dify-official-plugins/pull/4521)
- **图表绘制** · 横轴标签重复时仍按原顺序绘制折线。饼图类别和数值数量不一致时提示错误，避免遗漏数据。[#4523](https://github.com/langgenius/dify-official-plugins/pull/4523) · [#4525](https://github.com/langgenius/dify-official-plugins/pull/4525)
- **工具调用** · 区分搜索无结果、输入为空和服务端报错，让调用方知道何时需要补充参数。[#4542](https://github.com/langgenius/dify-official-plugins/pull/4542) · [#4540](https://github.com/langgenius/dify-official-plugins/pull/4540) · [#4538](https://github.com/langgenius/dify-official-plugins/pull/4538)
- **数据与工具执行** · SQLite 查询保留同名列的全部值，Telegraph 验证账号时不再发布测试页，单次发布只调用一次创建接口。[#4554](https://github.com/langgenius/dify-official-plugins/pull/4554) · [#4553](https://github.com/langgenius/dify-official-plugins/pull/4553)
- **文档工程** · 修复跨平台路径和嵌套代码块引起的校验误报，补齐产品导航链接校验，保留 OpenAPI 嵌套示例的完整错误路径，同步中文版 AI 辅助贡献指南。[Dify Docs #1415](https://github.com/langgenius/dify-docs/pull/1415) · [#1421](https://github.com/langgenius/dify-docs/pull/1421) · [#1425](https://github.com/langgenius/dify-docs/pull/1425) · [#1432](https://github.com/langgenius/dify-docs/pull/1432) · [Dify #49508](https://github.com/langgenius/dify/pull/49508)

[官方插件已合并 PR](https://github.com/langgenius/dify-official-plugins/pulls?q=is%3Apr+is%3Amerged+author%3ATeRiRi-H) · [插件贡献者列表](https://github.com/langgenius/dify-official-plugins/graphs/contributors) · [Dify 相关已合并 PR](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+org%3Alanggenius+author%3ATeRiRi-H&type=pullrequests)

</details>

<details>
<summary>其他上游贡献 · AgentScope、LightRAG、DeerFlow、ms-swift、RAGFlow</summary>

- [AgentScope #4591](https://github.com/agentscope-ai/agentscope/pull/4591) · 静态 RAG 只检索有效输入，过滤工具调用和思考内容。
- [LightRAG #5246](https://github.com/HKUDS/LightRAG/pull/5246) · 重排服务返回的错误消息无法解码时，仍保留 HTTP 状态码供重试策略判断。
- [DeerFlow #9573](https://github.com/bytedance/deer-flow/pull/9573) · 修复 DuckDB 映射以带时区时间为键时，导出 JSON 会丢失条目的问题。 [#9664](https://github.com/bytedance/deer-flow/pull/9664) 修复 Windows 下大型 CSV 回归测试因用例 ID 过长而无法执行的问题，保留原测试数据和断言。
- [ms-swift #10888](https://github.com/modelscope/ms-swift/pull/10888) · 解析 Qwen 工具调用时保留参数里的缩进和末尾空白。
- [RAGFlow #23853](https://github.com/infiniflow/ragflow/pull/23853) · Python SDK 保留分块类型，调用方可以区分图片与文本。

[查看全部上游已合并 PR](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3ATeRiRi-H+-user%3ATeRiRi-H&type=pullrequests)

</details>

## 🚀 Featured Projects

### [星帆 · 电商经营 Agent](https://github.com/TeRiRi-H/ecommerce-ops-agent)

**「最近七天销售额最高的十款商品，哪些需要补货？」** 星帆按渠道找出热销商品，逐款核对全店库存。查不到库存记录时，页面会标明「证据不足」，避免把缺失数据算作库存充足。

我还做了自然语言工作流。运营说「每周一早上九点分析上周销售、库存风险和客户流失，生成报告，异常时建待办」，星帆就生成一份可在画布上试跑的草稿。发布后才会定时执行，遇到异常会创建待办，重复执行时会去重。

[在线体验星帆（免登录，只读）](https://ops.teririh.icu/) · [场景回放](https://ops.teririh.icu/?view=demo)

[经营概览](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/docs/overview.png) · [工作流画布](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/docs/v2.0.md) · [自然语言工作流](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/docs/v2.2.md) · [检索与观测](https://github.com/TeRiRi-H/ecommerce-ops-agent/blob/main/docs/v2.3.md)

### [Meet · 碰个面](https://github.com/TeRiRi-H/meet)

**「晚五分钟开饭，还是每人多花十几元？」** 朋友各自填出发地、时间和预算，Meet 用高德路线估算到店时间。没有餐厅满足所有条件时，它会算出需要放宽多少时间或预算，让大家投票。

我用已获取的路线和餐厅数据在浏览器里重新排序，拖动预算和时间滑条无需重新请求地图。分享页展示行程耗时和到达时间，隐藏个人出发地、私密预算和备注。

[体验「周五三人晚餐」](https://meet.teririh.icu/demo) · [系统设计](https://github.com/TeRiRi-H/meet/blob/main/docs/design.md)

## 🛠 Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,ts,react,nextjs,redis,mysql,docker,git,linux&amp;perline=10" alt="Python, FastAPI, TypeScript, React, Next.js, Redis, MySQL, Docker, Git, Linux" />
</p>

## 🐍 Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TeRiRi-H/TeRiRi-H/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/TeRiRi-H/TeRiRi-H/output/github-snake.svg" alt="TeRiRi-H 的 GitHub 贡献日历" />
</picture>
