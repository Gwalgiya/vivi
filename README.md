# vivi

面向简体中文稿件的编辑 Skill，当前版本为 **0.2.2-beta**。

## 功能

- 去 AI 味：清理模板腔、空泛评价、机械排比和冗余表达。
- 改善结构：理顺文章主线、段落顺序、论据位置与衔接。
- 调整表达：保留原意与个人文风，在材料充分时突出细节、真实情感和读者能理解的处境。

保护原稿的事实、数字、引文、观点、限定条件与真实的不确定性。不虚构细节、心理、经历或反转，不以煽情或检测分数作为质量标准。

## 使用

将本仓库的 `skills/vivi` 整个目录放入目标 Agent 的 Skills 目录；若目标 Agent 支持文件包导入，可将该目录打包导入。请保留 `references` 附属文件，供 Agent 按需读取。

调用示例：

> 使用 $vivi 润色下面的稿件，保留原意和我的语气，直接给终稿。

也可指定“轻改”“标准润色”“重整结构”或“只检查，不改写全文”。具体调用语法以目标 Agent 为准。

## 文件

- `skills/vivi/SKILL.md`：核心指令、编辑边界和流程。
- `skills/vivi/references/editing-rules.md`：中文表达问题与文体规则。
- `skills/vivi/references/resonance.md`：人情味与共鸣的编辑方法。
- `skills/vivi/references/examples.md`：正反例与边界。
- `skills/vivi/references/sources.md`：项目参考、研究来源与适用限制。
- `skills/vivi/agents/openai.yaml`：可选界面元数据。
- `skills/vivi/assets/icon.png`：图标。

## 说明

本 Skill 只编辑已有稿件，不承担资料检索、内容策划、原创扩写或英文润色。文风校准依赖用户提供的样稿、反馈或运行环境可用的偏好，不自带跨平台记忆服务。

本版本进行过样稿试改，实际效果仍需结合个人使用反馈验证。研究参考与编辑建议不构成必然提升共鸣的效果保证。
