# python-learning
Python 学习笔记与练习代码

## Gemini 提交审核

每次向任意分支 push 后，GitHub Actions 会调用 Gemini 审核本次提交，并将结果评论到对应提交。首次使用前，在仓库 **Settings → Secrets and variables → Actions** 添加 `GEMINI_API_KEY`（Gemini API key）。可选地设置仓库变量 `GEMINI_MODEL` 以指定模型；默认使用 `gemini-2.5-flash`。

提交说明和代码差异会发送给 Gemini API 进行审核。若提交说明没有明确可验证的目标，审核会注明无法判断是否完成。