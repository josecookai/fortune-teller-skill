# Fortune Teller Skill

AI-powered fortune telling with BaZi (八字), Western Zodiac, and Tarot. Auto-detects language (中文/English).

## Features

- 🎯 **BaZi (八字)**: Chinese astrology chart calculation with Five Elements analysis
- 🔮 **Zodiac**: Daily horoscope for all 12 signs
- 🃏 **Tarot**: Three-card spread and Celtic Cross readings
- 💕 **Compatibility**: Zodiac matching analysis
- 🌟 **Daily Fortune**: Quick today's fortune
- 🌍 **Auto Language**: Detects Chinese/English from input

## Installation

```bash
clawdhub install fortune-teller
```

## Usage

### CLI Commands

```bash
# BaZi (八字) chart
fortune bazi 1990-05-20
fortune bazi 1995-08-20T10:30

# Daily horoscope
fortune zodiac leo
fortune zodiac 狮子座

# Tarot reading
fortune tarot "Career advice?"

# Compatibility
fortune match leo scorpio
fortune match 天蝎座 双鱼座

# Today's fortune
fortune today
```

### Examples

**Chinese Input → Chinese Output:**
```
> fortune bazi 1990-05-20
🎯 八字命盘解析
...
```

**English Input → English Output:**
```
> fortune zodiac leo
🔮 Leo ♌
...
```

## Technical Details

- Pure Python, no external dependencies
- Traditional Chinese calendar algorithms
- 22 Major Arcana Tarot cards
- Element-based compatibility (Fire/Earth/Air/Water)

## License

MIT
