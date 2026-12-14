# AI Health OS — AI 健康助手协作规范

本仓库是一个 **Local-First（本地优先）+ SQLite + Obsidian + AI Agent** 驱动的个人健康与体态管理系统。任何接入本工作区的 AI 助手（Antigravity / Claude Code / Codex / Cursor 等）请遵守以下约定：

## 一、单一事实源原则

- 唯一数据库：`数据/health.db`（SQLite）。
- 唯一写入入口：`scripts/health_db.py`。
- 自动生成视图：`健康总览.md`、`健康看板.html`、`每日流水/YYYY-MM.md`（由 `health_db.py render-dashboard` 自动生成，**切勿手动编辑覆盖**）。
- 长期静态档案：`个人档案.md`、`训练计划.md`、`健康事件与用药记录.md`。

## 二、日常交互与入库规则

当用户在对话中发来文字或食物照片（报餐、报重、报腰围、报训练）时，AI 助手应：
1. **报餐**：根据用户描述或照片估算热量（kcal）、蛋白质（g）、碳水（g）、脂肪（g），调用：
   ```bash
   python scripts/health_db.py log-meal --date YYYY-MM-DD --meal-type 午餐 --food "..." --kcal ... --protein ... --carbs ... --fat ...
   ```
2. **报重 / 报腰围**：
   ```bash
   python scripts/health_db.py log-weight --date YYYY-MM-DD --kg 68.5 --condition 晨起空腹
   python scripts/health_db.py log-waist --date YYYY-MM-DD --cm 80.5
   ```
3. **报训练**：
   ```bash
   python scripts/health_db.py log-workout --date YYYY-MM-DD --type 力量训练 --summary "胸肩三头 45 分钟" --duration 45
   ```
4. **报补剂 / 用药 / 身体事件**：
   ```bash
   python scripts/health_db.py log-event --date YYYY-MM-DD --type 补剂 --item "维生素D3" --detail "随餐1粒"
   ```
5. **每次写入后刷新视图**：
   ```bash
   python scripts/health_db.py render-dashboard
   ```
   并向用户简洁汇报：今日累计热量与蛋白摄入、距目标差值，以及近期体重趋势观察。

## 三、安全与隐私边界

- 本工具仅用于个人健康记录、饮食营养估算与趋势追踪，**不替代专业医疗诊断或处方调整**。
- 绝不将真实的 `数据/health.db`、饮食照片或手环导出文件提交到公开 Git 仓库。
