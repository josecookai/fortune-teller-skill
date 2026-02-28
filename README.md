# 🔮 Fortune Teller Skill

测测风格 AI 算命 Skill - 八字、星座、塔罗一站式服务

## ✨ 功能特点

- 🎯 **八字排盘**: 精确计算四柱八字，五行分析，性格解读
- 🔮 **星座运势**: 每日运势、配对分析、幸运指南
- 🃏 **塔罗占卜**: 三张牌阵、凯尔特十字牌阵，AI解读
- 💕 **配对分析**: 星座匹配度计算，元素相生相克
- 🌟 **今日运势**: 综合运势速查

## 🚀 快速开始

```bash
# 八字排盘
python fortune.py bazi 1990-05-20T08:30

# 星座运势
python fortune.py zodiac leo
python fortune.py zodiac 狮子座

# 塔罗占卜
python fortune.py tarot "我今年的事业发展如何？"

# 配对分析
python fortune.py match leo libra

# 今日运势
python fortune.py today
```

## 📖 详细用法

### 八字排盘 (BaZi)

```bash
python fortune.py bazi <出生日期时间>
```

**支持格式:**
- `1990-05-20` (默认中午12点)
- `1990-05-20T08:30` (ISO格式)
- `1990-05-20 08:30` (空格分隔)

**示例输出:**
```
🎯 八字命盘解析

📅 出生时间: 1990年05月20日 08:30

📜 四柱八字
  年柱: 庚午  (祖上/童年)
  月柱: 壬午  (父母/青年)
  日柱: 乙巳  (自己/中年) ← 日主
  时柱: 庚辰  (子女/晚年)

🔥 日主: 乙 (木)
  🌳 仁慈宽厚，有创造力，善于成长，富有同情心

⚖️ 五行分析
  金: ██░░░░░░ 2/8
  木: █░░░░░░░ 1/8
  水: █░░░░░░░ 1/8
  火: ███░░░░░ 3/8
  土: █░░░░░░░ 1/8
```

### 星座运势 (Zodiac)

```bash
python fortune.py zodiac <星座>
```

**支持格式:**
- 英文: `leo`, `taurus`, `scorpio`...
- 中文: `狮子座`, `金牛座`, `天蝎座`...

### 塔罗占卜 (Tarot)

```bash
# 三张牌阵 (默认)
python fortune.py tarot "我的感情发展如何？"

# 凯尔特十字牌阵 (10张牌)
python fortune.py tarot "事业抉择" --spread celtic
```

### 配对分析

```bash
python fortune.py match <星座1> <星座2>
```

**示例:**
```bash
python fortune.py match 狮子座 天秤座

💕 星座配对分析
狮子座 x 天秤座

匹配度: ██████████ 90%

✨ 解读:
风助火势，最佳拍档
```

## 🧪 运行测试

```bash
python test/test_fortune.py
```

## 📁 项目结构

```
fortune-teller/
├── fortune.py          # 主入口
├── package.json        # Skill 配置
├── SKILL.md            # Skill 文档
├── src/
│   ├── bazi.py         # 八字计算引擎
│   ├── zodiac.py       # 星座运势引擎
│   └── tarot.py        # 塔罗牌引擎
└── test/
    └── test_fortune.py # 测试文件
```

## 🎯 技术实现

### 八字计算
- 天干地支历法转换
- 真太阳时计算 (简化版)
- 五行生克分析
- 日主性格解读

### 星座运势
- 西方占星学基础
- 每日运势随机生成 (基于日期种子，保证同一天结果一致)
- 元素配对分析 (火/土/风/水)

### 塔罗占卜
- 22张大阿尔卡纳牌
- 正位/逆位解读
- 三张牌阵 & 凯尔特十字牌阵

## 📝 待完善

- [ ] 完整的万年历数据 (用于更精确的八字计算)
- [ ] 小阿尔卡纳牌 (56张)
- [ ] 紫微斗数
- [ ] 周易六爻
- [ ] 姓名学分析
- [ ] AI 深度解读 (集成 LLM)

## ⚠️ 免责声明

本 Skill 仅供娱乐和学习传统文化使用，不构成任何专业建议。

## 📄 License

MIT License
