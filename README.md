# vivi

面向简体中文稿件的编辑 Skill，当前版本为 **0.4.0-beta**。

## 功能

- 去 AI 味：清理模板腔、空泛评价、机械排比和冗余表达。
- 改善结构：理顺文章主线、段落顺序、论据位置与衔接。
- 调整表达：保留原意与个人文风，在材料充分时突出细节、真实情感和读者能理解的处境。

保护原稿的事实、数字、引文、观点、限定条件与真实的不确定性。不虚构细节、心理、经历或反转，不以煽情或检测分数作为质量标准。

## 默认成文方式

除小说或用户另有要求外，以作者“我”的第一人称阐述已有观点。按作者的中心问题整合证据和参考观点，输出完整文章；正文不堆砌作者、书目和引用链接，参考资料统一放在文末，便于直接粘贴发布。保留必要的研究归属、争议与不确定性，不虚构个人经历或把他人的研究据为己有。

## 使用

将本仓库的 `skills/vivi` 整个目录放入目标 Agent 的 Skills 目录；若目标 Agent 支持文件包导入，可将该目录打包导入。请保留 `references` 附属文件，供 Agent 按需读取。

调用示例：

> 使用 $vivi 润色下面的稿件，保留原意和我的语气，以我的视角整合观点，参考资料统一放文末，直接给终稿。

也可指定“轻改”“标准润色”“重整结构”或“只检查，不改写全文”。具体调用语法以目标 Agent 为准。

## 指定表述风格

> 使用 $vivi，以文艺、克制的风格润色下面的文章，保留原意。

> 使用 $vivi，以幽默风格润色，笑点不要太密，参考资料放文末。

已提供“文艺”“幽默”两份通用起始档案，尚非个人语料蒸馏结果。可以指定轻度、中度或鲜明的风格，也可给出主风格与修饰条件。没有预设的风格会按用户描述应用；未指定风格时不自动套预设。

## 让其他 Agent 提交风格

按 [风格接口](skills/vivi/references/style-interface.md)，让蒸馏 Agent 使用 [JSON 模板](skills/vivi/styles/profile-template.json) 生成独立档案，并附 [索引](skills/vivi/styles/index.json) 的新增或更新项。

每份档案包含可执行规则、原因与例外、强度、前后对照、来源状态和版本。用户明确导入或启用时，校验后与索引一起更新，并记入优化日志。按附件风格改一篇文章，不自动改变长期档案。

可选结构校验：`python3 skills/vivi/scripts/validate_styles.py`。只用 Python 3 标准库；无代码执行能力的 Agent 也可按字段约定检查并读取档案。

## 文件

- `skills/vivi/SKILL.md`：核心指令、编辑边界和流程。
- `skills/vivi/references/editing-rules.md`：中文表达问题与文体规则。
- `skills/vivi/references/resonance.md`：人情味与共鸣的编辑方法。
- `skills/vivi/references/examples.md`：正反例与边界。
- `skills/vivi/references/sources.md`：项目参考、研究来源与适用限制。
- `skills/vivi/references/style-interface.md`：风格蒸馏提交、导入与升级约定。
- `skills/vivi/styles/`：索引、风格档案与模板，按需加载。
- `skills/vivi/scripts/validate_styles.py`：索引与档案结构校验。
- [优化日志](skills/vivi/references/optimization-log.md)：版本优化、用户反馈与验证范围。
- `skills/vivi/agents/openai.yaml`：可选界面元数据。
- `skills/vivi/assets/icon.png`：图标。

## 说明

本 Skill 只编辑已有稿件，不承担资料检索、内容策划、原创扩写或英文润色。文风校准依赖用户提供的样稿、反馈或运行环境可用的偏好，不自带跨平台记忆服务。

本版本进行过样稿试改，实际效果仍需结合个人使用反馈验证。研究参考与编辑建议不构成必然提升共鸣的效果保证。
