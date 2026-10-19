# 设计来源

本 Beta 的指令、规则表和示例为针对简体中文编辑任务重新编写的内容，不打包第三方源码或原项目示例。以下项目提供设计参考，不代表本 Skill 已实现其全部能力，也不据此宣称编辑效果。

- [holygeek00/humanizer-zh-cn](https://github.com/holygeek00/humanizer-zh-cn)：参考中文表达问题分类、上下文判断与避免误伤的原则。原项目基于 blader/humanizer，声明 MIT 许可。
- [blader/humanizer](https://github.com/blader/humanizer)，Siqi Chen：参考识别、改写、复核的流程，以及保护信息和个人文风的原则。原项目声明 MIT 许可。不采用英文词表、英文标点习惯或添加作者反应的做法。
- [7ebastian/style-skill-builder](https://github.com/7ebastian/style-skill-builder)：参考结构、表达、正反例和检查清单的组织方式。原项目声明 MIT 许可。
- [marcusnelson/write-like-me-claude-skill](https://github.com/marcusnelson/write-like-me-claude-skill)：参考附带理由、例外和适用范围的文风规范。原项目声明 MIT 许可，不移植平台记忆机制。
- [Percona-Lab/MYNAH](https://github.com/Percona-Lab/MYNAH)：参考按场景判断文风，以及区分稳定习惯和偶发错误。原项目声明 MIT 许可，不移植语料采集和跨平台存储。

LangMem 不作为本版本的运行依赖。运行本 Skill 无需以上仓库或专用 API。


## 人情味与共鸣：研究与编辑推论

以下文献用于设计启发，不作为中文编辑技巧的直接效果证明。用户材料中的[1]—[8]未附书目，未将其视作已经核验的引文。英文研究文献只提供认知与阅读研究参考，不引入英文句法、词表或标点规则。

1. Green, M. C., & Brock, T. C. (2000). The role of transportation in the persuasiveness of public narratives. Journal of Personality and Social Psychology, 79(5), 701–721. DOI: [10.1037/0022-3514.79.5.701](https://doi.org/10.1037/0022-3514.79.5.701)；[PubMed摘要](https://pubmed.ncbi.nlm.nih.gov/11079236/)。本次核查摘要。实验研究了叙事投入（涉及意象、情感和注意）与故事相关信念、人物评价的关系，不直接证明某种中文描写技巧必然提升共鸣。编辑推论：保护可理解的叙事与已有情感线索；不以故事的感染力代替证据。

2. Shen, J., Mire, J., Park, H. W., Breazeal, C., & Sap, M. (2024). HEART-felt Narratives: Tracing Empathy and Narrative Style in Personal Stories with LLMs. EMNLP 2024, 1026–1046. DOI: [10.18653/v1/2024.emnlp-main.59](https://aclanthology.org/2024.emnlp-main.59/)；[预印本正文](https://arxiv.org/html/2405.17633v1)。核查正式出版信息、摘要和预印本的方法、结果与限制。研究结合叙事特征标注、众包共情判断与统计建模，观察情绪鲜明度、人物和情节特征、读者经验等因素的关联，并显示同一故事的共情反应存在差异。未把改写技巧随机分配来检验本 Skill 的效果，不将模型路径直接写成确定因果。编辑推论：有选择地突出已有感受、处境与事件，尊重读者和文体差异，不堆“情绪词”。

3. Berger, J., Moe, W. W., & Schweidel, D. A. (2023). What Holds Attention? Linguistic Drivers of Engagement. Journal of Marketing, 87(5). DOI: [10.1177/00222429231152880](https://journals.sagepub.com/doi/10.1177/00222429231152880)。核查摘要、结果与讨论。文章结合自然阅读数据与实验，讨论易处理的具体、熟悉语言及情绪对持续注意的作用；注意力指标不等于共情、准确性或文章质量。编辑推论：使用易懂且准确的表达，避免把引发焦虑当成编辑目标，不据此要求高密度悬念或反转。

适用限制：研究材料、读者群体和任务不等同于简体中文财经稿或散文，迁移属于待验证的编辑设计。未找到足够依据把“名言开头”“家庭教育爱等题材”或“密集刺激点”设为普遍有效的硬规则；仅作为有条件的写作选择，且不改变原稿事实、题材和立场。
