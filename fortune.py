"""
Fortune Teller Skill - Main Entry (Multi-language Support)
测测风格 AI 算命 Skill - 自动语言检测

Usage:
    clawdbot fortune bazi <birthdate>      # 八字排盘
    clawdbot fortune zodiac <sign>         # 星座运势
    clawdbot fortune tarot [question]      # 塔罗占卜
    clawdbot fortune match <s1> <s2>       # 配对分析
    clawdbot fortune today                 # 今日综合运势

Auto-detects language from user input (中文/English)
"""

import sys
import argparse
from datetime import datetime
from typing import Optional

# Import engines
from src.bazi import BaZiCalculator
from src.zodiac import ZodiacEngine
from src.tarot import TarotEngine
from src.i18n import (
    I18n, WESTERN_NAMES_EN, WUXING_EN, ELEMENTS_EN,
    HOROSCOPE_TEMPLATES_EN, PERSONALITIES_EN, PATTERNS_EN,
    LUCKY_COLORS_EN, TAROT_CARDS_EN, TAROT_MEANINGS_EN,
    COMPATIBILITY_DESC_EN
)


class FortuneTeller:
    """测测风格算命主类 - 多语言支持"""
    
    def __init__(self, lang: str = 'zh'):
        self.lang = lang
        self.i18n = I18n(lang)
        self.bazi = BaZiCalculator()
        self.zodiac = ZodiacEngine()
        self.tarot = TarotEngine()
    
    def bazi_reading(self, birth_str: str) -> str:
        """八字排盘解读"""
        t = self.i18n.t
        
        try:
            # 解析日期时间
            birth_str = birth_str.replace(' ', 'T')
            if 'T' not in birth_str:
                birth_str += 'T12:00'
            
            birth_datetime = datetime.fromisoformat(birth_str)
            chart = self.bazi.calculate(birth_datetime)
            wuxing = self.bazi.get_wuxing_analysis(chart)
            
            return self._generate_bazi_reading(chart, wuxing, birth_datetime)
            
        except Exception as e:
            if self.lang == 'en':
                return f"❌ Invalid date format. Use: YYYY-MM-DD or YYYY-MM-DDTHH:MM\nExample: 1990-05-20 or 1990-05-20T08:30"
            else:
                return f"❌ 日期格式错误，请使用: YYYY-MM-DD 或 YYYY-MM-DDTHH:MM\n示例: 1990-05-20 或 1990-05-20T08:30"
    
    def _generate_bazi_reading(self, chart, wuxing, birth_datetime) -> str:
        """生成八字解读"""
        t = self.i18n.t
        is_en = self.lang == 'en'
        
        day_master = self.bazi.WUXING[chart.day.gan]
        
        if is_en:
            return self._generate_bazi_reading_en(chart, wuxing, birth_datetime, day_master)
        else:
            return self._generate_bazi_reading_zh(chart, wuxing, birth_datetime, day_master)
    
    def _generate_bazi_reading_zh(self, chart, wuxing, birth_datetime, day_master):
        """中文八字解读"""
        personalities = {
            '金': '⚔️ 刚毅果断，重义气，有领导力，做事有决断力',
            '木': '🌳 仁慈宽厚，有创造力，善于成长，富有同情心',
            '水': '💧 聪明灵活，善于交际，适应力强，思维敏捷',
            '火': '🔥 热情积极，有感染力，行动力强，乐观开朗',
            '土': '🏔️ 稳重踏实，诚信可靠，包容性强，有耐心'
        }
        
        patterns = {
            '金': '从革格 - 适合金融、法律、管理等需要决断力的领域',
            '木': '曲直格 - 适合教育、文化、艺术等创造性工作',
            '水': '润下格 - 适合贸易、物流、咨询等流动性强的行业',
            '火': '炎上格 - 适合演艺、营销、公关等需要表现力的工作',
            '土': '稼穑格 - 适合房地产、农业、建筑等稳定性强的行业'
        }
        
        lucky_colors = {
            '金': '白色、金色、银色',
            '木': '绿色、青色、翠色',
            '水': '黑色、蓝色、灰色',
            '火': '红色、紫色、粉色',
            '土': '黄色、棕色、咖啡色'
        }
        
        counts = wuxing['counts']
        
        return f"""
🎯 八字命盘解析

📅 出生时间: {birth_datetime.strftime('%Y年%m月%d日 %H:%M')}

━━━━━━━━━━━━━━━━━━━━━
📜 四柱八字
━━━━━━━━━━━━━━━━━━━━━
  年柱: {chart.year}  (祖上/童年)
  月柱: {chart.month}  (父母/青年)
  日柱: {chart.day}  (自己/中年) ← 日主
  时柱: {chart.hour}  (子女/晚年)

━━━━━━━━━━━━━━━━━━━━━
🔥 日主分析: {chart.day.gan} ({day_master})
━━━━━━━━━━━━━━━━━━━━━
{personalities.get(day_master, '独特个性')}

建议发展方向: {patterns.get(day_master, '根据兴趣选择')}

━━━━━━━━━━━━━━━━━━━━━
⚖️ 五行分析
━━━━━━━━━━━━━━━━━━━━━
  金: {'█' * counts['金']}{'░' * (8-counts['金'])} {counts['金']}/8
  木: {'█' * counts['木']}{'░' * (8-counts['木'])} {counts['木']}/8
  水: {'█' * counts['水']}{'░' * (8-counts['水'])} {counts['水']}/8
  火: {'█' * counts['火']}{'░' * (8-counts['火'])} {counts['火']}/8
  土: {'█' * counts['土']}{'░' * (8-counts['土'])} {counts['土']}/8

主导五行: {wuxing['dominant']} | 偏弱: {wuxing['weak']}
平衡状态: {wuxing['balance']}

💡 建议:
• 喜用: {self._get_favorable_element_zh(wuxing)} 相关事物对你有利
• 幸运色: {lucky_colors.get(day_master)}
• 幸运数: {hash(chart.day.gan) % 9 + 1}
        """.strip()
    
    def _generate_bazi_reading_en(self, chart, wuxing, birth_datetime, day_master):
        """英文八字解读"""
        day_master_en = WUXING_EN.get(day_master, day_master)
        
        personalities = PERSONALITIES_EN
        patterns = PATTERNS_EN
        lucky_colors = LUCKY_COLORS_EN
        
        counts = wuxing['counts']
        wuxing_list = ['Metal', 'Wood', 'Water', 'Fire', 'Earth']
        wuxing_map = {'金': 'Metal', '木': 'Wood', '水': 'Water', '火': 'Fire', '土': 'Earth'}
        dominant_en = wuxing_map.get(wuxing['dominant'], wuxing['dominant'])
        weak_en = wuxing_map.get(wuxing['weak'], wuxing['weak'])
        
        balance_status = {
            '五行平衡': 'Balanced',
            '略有偏颇': 'Slightly Imbalanced',
            '五行偏枯': 'Imbalanced'
        }.get(wuxing['balance'], wuxing['balance'])
        
        return f"""
🎯 BaZi Chart Analysis

📅 Birth Time: {birth_datetime.strftime('%Y-%m-%d %H:%M')}

━━━━━━━━━━━━━━━━━━━━━
📜 Four Pillars
━━━━━━━━━━━━━━━━━━━━━
  Year:  {chart.year}  (Ancestors/Childhood)
  Month: {chart.month} (Parents/Youth)
  Day:   {chart.day} (Self/Mid-life) ← Day Master
  Hour:  {chart.hour} (Children/Old age)

━━━━━━━━━━━━━━━━━━━━━
🔥 Day Master: {chart.day.gan} ({day_master_en})
━━━━━━━━━━━━━━━━━━━━━
{personalities.get(day_master, 'Unique personality')}

Career Direction: {patterns.get(day_master, 'Follow your interests')}

━━━━━━━━━━━━━━━━━━━━━
⚖️ Five Elements Analysis
━━━━━━━━━━━━━━━━━━━━━
  Metal: {'█' * counts['金']}{'░' * (8-counts['金'])} {counts['金']}/8
  Wood:  {'█' * counts['木']}{'░' * (8-counts['木'])} {counts['木']}/8
  Water: {'█' * counts['水']}{'░' * (8-counts['水'])} {counts['水']}/8
  Fire:  {'█' * counts['火']}{'░' * (8-counts['火'])} {counts['火']}/8
  Earth: {'█' * counts['土']}{'░' * (8-counts['土'])} {counts['土']}/8

Dominant: {dominant_en} | Weak: {weak_en}
Balance: {balance_status}

💡 Suggestions:
• Favorable: {self._get_favorable_element_en(wuxing)} will benefit you
• Lucky Color: {lucky_colors.get(day_master)}
• Lucky Number: {hash(chart.day.gan) % 9 + 1}
        """.strip()
    
    def _get_favorable_element_zh(self, wuxing):
        """中文喜用建议"""
        weak = wuxing['weak']
        favors = {
            '金': '白色、金色，西方，秋季',
            '木': '绿色、青色，东方，春季',
            '水': '黑色、蓝色，北方，冬季',
            '火': '红色、紫色，南方，夏季',
            '土': '黄色、棕色，中央，四季末'
        }
        return favors.get(weak, '根据具体情况')
    
    def _get_favorable_element_en(self, wuxing):
        """英文喜用建议"""
        weak = wuxing['weak']
        favors = {
            '金': 'White, Gold, West, Autumn',
            '木': 'Green, East, Spring',
            '水': 'Black, Blue, North, Winter',
            '火': 'Red, Purple, South, Summer',
            '土': 'Yellow, Brown, Center, All seasons'
        }
        return favors.get(weak, 'Depends on situation')
    
    def zodiac_horoscope(self, sign: str) -> str:
        """星座运势"""
        if self.lang == 'en':
            return self._zodiac_horoscope_en(sign)
        else:
            return self._zodiac_horoscope_zh(sign)
    
    def _zodiac_horoscope_zh(self, sign: str) -> str:
        """中文星座运势"""
        fortune = self.zodiac.get_daily_horoscope(sign)
        return self.zodiac.format_horoscope(fortune)
    
    def _zodiac_horoscope_en(self, sign: str) -> str:
        """英文星座运势"""
        import random
        
        sign = sign.lower()
        sign_en = WESTERN_NAMES_EN.get(sign, sign.capitalize())
        
        date_str = datetime.now().strftime('%Y-%m-%d')
        random.seed(date_str + sign)
        
        templates = HOROSCOPE_TEMPLATES_EN
        
        scores = {
            'overall': random.randint(60, 95),
            'career': random.randint(50, 100),
            'love': random.randint(50, 100),
            'wealth': random.randint(40, 95),
            'health': random.randint(60, 100)
        }
        
        colors = ['Red', 'Blue', 'Green', 'Yellow', 'Purple', 'White', 'Black', 'Pink']
        directions = ['East', 'South', 'West', 'North', 'Southeast', 'Southwest', 'Northeast', 'Northwest']
        
        return f"""
🔮 {sign_en}
📅 {date_str}

⭐ Overall: {scores['overall']}/100
   {random.choice(templates['general'])}

💼 Career: {scores['career']}/100
   {random.choice(templates['career'])}

💕 Love: {scores['love']}/100
   {random.choice(templates['love'])}

💰 Wealth: {scores['wealth']}/100
   {random.choice(templates['wealth'])}

🏃 Health: {scores['health']}/100
   {random.choice(templates['health'])}

🍀 Lucky Number: {random.randint(1, 99)}
🎨 Lucky Color: {random.choice(colors)}
🧭 Lucky Direction: {random.choice(directions)}
        """.strip()
    
    def tarot_reading(self, question: Optional[str] = None, spread_type: str = 'three') -> str:
        """塔罗占卜"""
        if self.lang == 'en':
            return self._tarot_reading_en(question, spread_type)
        else:
            return self._tarot_reading_zh(question, spread_type)
    
    def _tarot_reading_zh(self, question: Optional[str], spread_type: str) -> str:
        """中文塔罗"""
        if spread_type == 'celtic':
            spread = self.tarot.draw_celtic_cross()
        else:
            spread = self.tarot.draw_three_card()
        
        return self.tarot.interpret(spread, question)
    
    def _tarot_reading_en(self, question: Optional[str], spread_type: str) -> str:
        """英文塔罗"""
        if spread_type == 'celtic':
            spread = self.tarot.draw_celtic_cross()
            positions = [
                "Present Situation",
                "Challenge/Obstacle",
                "Foundation",
                "Recent Past",
                "Best Outcome/Goal",
                "Near Future",
                "Your Attitude",
                "External Influences",
                "Hopes/Fears",
                "Final Outcome"
            ]
        else:
            spread = self.tarot.draw_three_card()
            positions = ["Past", "Present", "Future"]
        
        lines = [
            f"🔮 {'Celtic Cross' if spread_type == 'celtic' else 'Three Card Spread'}",
            ""
        ]
        
        if question:
            lines.append(f"❓ Your Question: {question}")
            lines.append("")
        
        cards = spread['cards']
        for i, card in enumerate(cards):
            card_name_en = TAROT_CARDS_EN.get(card['name_cn'], card['name'])
            status = "Reversed" if card['is_reversed'] else "Upright"
            meaning = TAROT_MEANINGS_EN.get(card['name'], {}).get(
                'reversed' if card['is_reversed'] else 'upright',
                'Mysterious energy'
            )
            
            emoji = "🙃" if card['is_reversed'] else "🃏"
            pos_name = positions[i] if i < len(positions) else f"Position {i+1}"
            
            lines.append(f"{emoji} {pos_name}")
            lines.append(f"   {card_name_en} ({status})")
            lines.append(f"   💡 {meaning}")
            lines.append("")
        
        # Summary
        lines.append("✨ Overall Reading:")
        upright_count = sum(1 for c in cards if not c['is_reversed'])
        major_count = sum(1 for c in cards if c['suit'] == 'major')
        
        if upright_count == len(cards):
            lines.append("   All cards upright - energy flows smoothly, things will develop positively.")
        elif upright_count == 0:
            lines.append("   Multiple reversed cards - inner resistance or delays, more patience needed.")
        else:
            lines.append("   Mixed upright and reversed - ups and downs ahead, stay flexible.")
        
        if major_count >= 2:
            lines.append("   Many Major Arcana cards - this is an important life lesson with far-reaching impact.")
        
        return "\n".join(lines)
    
    def compatibility(self, sign1: str, sign2: str) -> str:
        """配对分析"""
        if self.lang == 'en':
            return self._compatibility_en(sign1, sign2)
        else:
            return self._compatibility_zh(sign1, sign2)
    
    def _compatibility_zh(self, sign1: str, sign2: str) -> str:
        """中文配对"""
        result = self.zodiac.get_compatibility(sign1, sign2)
        
        bars = '█' * (result['score'] // 10) + '░' * (10 - result['score'] // 10)
        
        advice = "非常般配！好好把握这段缘分" if result['score'] >= 80 else \
                 "需要磨合，但潜力很大" if result['score'] >= 60 else \
                 "挑战较大，需要更多理解和包容"
        
        return f"""
💕 星座配对分析

{result['sign1']} x {result['sign2']}

匹配度: {bars} {result['score']}%

✨ 解读:
{result['description']}

🔥 元素组合:
{result['element1'].capitalize()} + {result['element2'].capitalize()}

💡 建议:
{advice}
        """.strip()
    
    def _compatibility_en(self, sign1: str, sign2: str) -> str:
        """英文配对"""
        # 先获取结果
        result = self.zodiac.get_compatibility(sign1, sign2)
        
        # 获取英文星座名
        reverse_map = {v: k for k, v in self.zodiac.WESTERN_NAMES_CN.items()}
        
        sign1_lower = sign1.lower()
        sign2_lower = sign2.lower()
        
        if sign1_lower in reverse_map:
            sign1_en = reverse_map[sign1_lower]
        else:
            sign1_en = sign1_lower
            
        if sign2_lower in reverse_map:
            sign2_en = reverse_map[sign2_lower]
        else:
            sign2_en = sign2_lower
        
        sign1_display = WESTERN_NAMES_EN.get(sign1_en, sign1_en.capitalize())
        sign2_display = WESTERN_NAMES_EN.get(sign2_en, sign2_en.capitalize())
        
        # 元素
        elements = {
            'fire': ['aries', 'leo', 'sagittarius'],
            'earth': ['taurus', 'virgo', 'capricorn'],
            'air': ['gemini', 'libra', 'aquarius'],
            'water': ['cancer', 'scorpio', 'pisces']
        }
        
        elem1 = next((e for e, signs in elements.items() if sign1_en in signs), 'fire')
        elem2 = next((e for e, signs in elements.items() if sign2_en in signs), 'fire')
        
        # 匹配度计算
        score, desc = COMPATIBILITY_DESC_EN.get(
            (elem1, elem2),
            COMPATIBILITY_DESC_EN.get((elem2, elem1), (70, "Need to learn more about each other"))
        )
        
        bars = '█' * (score // 10) + '░' * (10 - score // 10)
        
        advice = "Great match! Make the most of this connection" if score >= 80 else \
                 "Need磨合 but great potential" if score >= 60 else \
                 "Challenging, requires understanding and patience"
        
        return f"""
💕 Compatibility Analysis

{sign1_display} x {sign2_display}

Compatibility: {bars} {score}%

✨ Reading:
{desc}

🔥 Elements:
{ELEMENTS_EN.get(elem1, elem1)} + {ELEMENTS_EN.get(elem2, elem2)}

💡 Advice:
{advice}
        """.strip()
    
    def today_fortune(self) -> str:
        """今日运势"""
        if self.lang == 'en':
            return self._today_fortune_en()
        else:
            return self._today_fortune_zh()
    
    def _today_fortune_zh(self) -> str:
        """中文今日运势"""
        import random
        
        fortunes = [
            "今日宜静不宜动，适合沉淀思考",
            "贵人运强，多与人交流会有收获",
            "财运亨通，可适当投资或理财",
            "感情运佳，适合表达心意",
            "注意健康，避免过度劳累",
            "创意迸发，适合开展新项目"
        ]
        
        colors = ['红色', '黄色', '蓝色', '绿色', '紫色', '白色']
        numbers = [random.randint(1, 99) for _ in range(3)]
        directions = ['东', '南', '西', '北', '东南', '西北']
        
        return f"""
🌟 今日综合运势

📅 {datetime.now().strftime('%Y年%m月%d日')}

✨ 运势概览:
{random.choice(fortunes)}

🍀 开运指南:
  幸运色: {random.choice(colors)}
  幸运数: {', '.join(map(str, numbers))}
  幸运方位: {random.choice(directions)}

💡 今日宜忌:
  ✅ 宜: 学习、思考、规划、整理
  ❌ 忌: 冲动决策、大额投资、争吵

"无论如何，保持积极心态就是最好的运势"
        """.strip()
    
    def _today_fortune_en(self) -> str:
        """英文今日运势"""
        import random
        
        fortunes = [
            "Good day for reflection and planning",
            "Helpful people around, network more",
            "Financial luck flowing, consider investments",
            "Romance luck good, express your feelings",
            "Watch your health, avoid overwork",
            "Creative inspiration flowing, start new projects"
        ]
        
        colors = ['Red', 'Yellow', 'Blue', 'Green', 'Purple', 'White']
        numbers = [random.randint(1, 99) for _ in range(3)]
        directions = ['East', 'South', 'West', 'North', 'Southeast', 'Northwest']
        
        return f"""
🌟 Today's Fortune

📅 {datetime.now().strftime('%Y-%m-%d')}

✨ Overview:
{random.choice(fortunes)}

🍀 Lucky Guide:
  Color: {random.choice(colors)}
  Numbers: {', '.join(map(str, numbers))}
  Direction: {random.choice(directions)}

💡 Do's & Don'ts:
  ✅ Do: Study, plan, organize
  ❌ Avoid: Impulsive decisions, big investments, arguments

"A positive mindset is the best fortune"
        """.strip()


def main():
    """CLI入口 - 自动语言检测"""
    parser = argparse.ArgumentParser(description='AI Fortune Teller - Auto Language Detection')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # bazi 命令
    bazi_parser = subparsers.add_parser('bazi', help='BaZi chart reading')
    bazi_parser.add_argument('birthdate', help='Birth date (YYYY-MM-DD or YYYY-MM-DDTHH:MM)')
    
    # zodiac 命令
    zodiac_parser = subparsers.add_parser('zodiac', help='Daily horoscope')
    zodiac_parser.add_argument('sign', help='Zodiac sign (e.g., leo, 狮子座)')
    
    # tarot 命令
    tarot_parser = subparsers.add_parser('tarot', help='Tarot reading')
    tarot_parser.add_argument('question', nargs='?', help='Your question')
    tarot_parser.add_argument('--spread', choices=['three', 'celtic'], default='three')
    
    # match 命令
    match_parser = subparsers.add_parser('match', help='Compatibility analysis')
    match_parser.add_argument('sign1', help='First zodiac sign')
    match_parser.add_argument('sign2', help='Second zodiac sign')
    
    # today 命令
    subparsers.add_parser('today', help="Today's fortune")
    
    # 语言选项（可选，默认自动检测）
    parser.add_argument('--lang', choices=['zh', 'en'], help='Language (auto-detect if not specified)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # 检测语言
    if args.lang:
        lang = args.lang
    else:
        # 从输入中检测语言
        text_to_check = ""
        if args.command == 'bazi':
            text_to_check = args.birthdate
        elif args.command == 'zodiac':
            text_to_check = args.sign
        elif args.command == 'tarot' and args.question:
            text_to_check = args.question
        elif args.command == 'match':
            text_to_check = args.sign1 + args.sign2
        
        lang = I18n.detect_language(text_to_check)
    
    teller = FortuneTeller(lang)
    
    if args.command == 'bazi':
        print(teller.bazi_reading(args.birthdate))
    elif args.command == 'zodiac':
        print(teller.zodiac_horoscope(args.sign))
    elif args.command == 'tarot':
        print(teller.tarot_reading(args.question, args.spread))
    elif args.command == 'match':
        print(teller.compatibility(args.sign1, args.sign2))
    elif args.command == 'today':
        print(teller.today_fortune())


if __name__ == '__main__':
    main()
