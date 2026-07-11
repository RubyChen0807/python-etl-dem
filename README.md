# Python ETL 示例项目

一个最小可运行的 ETL（Extract-Transform-Load）项目，用于学习 Git 与 GitHub。

## 项目结构

```
etl/
  extract.py     # 提取：读取 CSV
  transform.py   # 转换：去重、清洗、排序
  load.py        # 加载：写出 JSON
main.py          # 串联 ETL 流程
data/raw/        # 原始数据（纳入版本控制）
data/processed/  # 处理后产物（被 .gitignore 忽略）
```

## 运行

```bash
python3 main.py
```

输出示例：

```
[Extract] 读取 6 条原始记录
[Transform] 清洗后剩余 5 条记录
[Load] 已写入 .../data/processed/sales_report.json
```

---

## Git 学习笔记（本项目配套）

### 1. 初始化与身份配置
```bash
git init                      # 把当前目录变成 Git 仓库
git config user.name  "你的名字"
git config user.email "你的邮箱"   # 与 GitHub 注册邮箱一致
```

### 2. 日常提交
```bash
git status          # 看哪些文件改了
git add .           # 全部加入暂存区
git commit -m "feat: 初始化 ETL 项目"   # 提交
git log --oneline   # 查看历史
```

### 3. 推送到 GitHub
```bash
git branch -M main
git remote add origin git@github.com:你的用户名/你的仓库名.git
git push -u origin main
```

### 4. 分支
```bash
git switch -c dev   # 新建并切换分支
git switch main     # 切回主分支
git merge dev       # 合并
```
这是一个用于学习 Git 与 GitHub 的 Python ETL 示例项目。
