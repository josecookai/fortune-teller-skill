# 部署指南

## 方案 1: ClawHub 发布（推荐）

```bash
# 1. 登录 ClawHub
clawdhub login

# 2. 发布 Skill
clawdhub publish ./fortune-teller \
  --slug fortune-teller \
  --name "Fortune Teller" \
  --version 1.0.0 \
  --changelog "AI fortune telling with BaZi, Zodiac, Tarot. Auto language detection."
```

## 方案 2: GitHub 发布

```bash
# 创建 GitHub repo 并上传
git init
git add .
git commit -m "Initial release"
git remote add origin https://github.com/josecookai/fortune-teller-skill.git
git push -u origin main
```

## 方案 3: 本地手动安装

```bash
# 复制到 Clawdbot skills 目录
cp -r fortune-teller /root/clawd/skills/

# 或使用 tarball
tar -xzf fortune-teller-v1.0.0.tar.gz -C /root/clawd/skills/
```
