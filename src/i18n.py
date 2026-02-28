"""
Multi-language support for Fortune Teller
多语言支持模块
"""

from typing import Dict, Optional


class I18n:
    """国际化支持"""
    
    def __init__(self, lang: str = 'zh'):
        self.lang = lang if lang in ['zh', 'en'] else 'zh'
        self.translations = self._load_translations()
    
    def _load_translations(self) -> Dict:
        """加载翻译"""
        return {
            'zh': {
                'title_bazi': '🎯 八字命盘解析',
                'title_zodiac': '🔮 星座运势',
                'title_tarot': '🔮 塔罗占卜',
                'title_match': '💕 星座配对分析',
                'title_today': '🌟 今日综合运势',
                'birth_time': '📅 出生时间',
                'four_pillars': '📜 四柱八字',
                'year_pillar': '年柱',
                'month_pillar': '月柱',
                'day_pillar': '日柱',
                'hour_pillar': '时柱',
                'year_desc': '祖上/童年',
                'month_desc': '父母/青年',
                'day_desc': '自己/中年',
                'hour_desc': '子女/晚年',
                'day_master': '日主',
                'analysis': '分析',
                'wuxing': '五行',
                'lucky_color': '幸运色',
                'lucky_number': '幸运数',
                'lucky_direction': '幸运方位',
                'suggestion': '建议',
                'career': '事业',
                'love': '爱情',
                'wealth': '财运',
                'health': '健康',
                'overall': '综合运势',
                'date': '📅',
                'score': '分',
                'compatibility': '匹配度',
                'element': '元素组合',
                'advice': '建议',
                'past': '过去',
                'present': '现在',
                'future': '未来',
                'upright': '正位',
                'reversed': '逆位',
                'reading': '解读',
                'dos': '✅ 宜',
                'donts': '❌ 忌',
                'study': '学习、思考、规划、整理',
                'avoid': '冲动决策、大额投资、争吵',
                'quote': '"无论如何，保持积极心态就是最好的运势"',
            },
            'en': {
                'title_bazi': '🎯 BaZi Chart Analysis',
                'title_zodiac': '🔮 Daily Horoscope',
                'title_tarot': '🔮 Tarot Reading',
                'title_match': '💕 Compatibility Analysis',
                'title_today': '🌟 Today\'s Fortune',
                'birth_time': '📅 Birth Time',
                'four_pillars': '📜 Four Pillars',
                'year_pillar': 'Year Pillar',
                'month_pillar': 'Month Pillar',
                'day_pillar': 'Day Pillar',
                'hour_pillar': 'Hour Pillar',
                'year_desc': 'Ancestors/Childhood',
                'month_desc': 'Parents/Youth',
                'day_desc': 'Self/Mid-life',
                'hour_desc': 'Children/Old age',
                'day_master': 'Day Master',
                'analysis': 'Analysis',
                'wuxing': 'Five Elements',
                'lucky_color': 'Lucky Color',
                'lucky_number': 'Lucky Numbers',
                'lucky_direction': 'Lucky Direction',
                'suggestion': 'Suggestion',
                'career': 'Career',
                'love': 'Love',
                'wealth': 'Wealth',
                'health': 'Health',
                'overall': 'Overall Fortune',
                'date': '📅',
                'score': '/100',
                'compatibility': 'Compatibility',
                'element': 'Elements',
                'advice': 'Advice',
                'past': 'Past',
                'present': 'Present',
                'future': 'Future',
                'upright': 'Upright',
                'reversed': 'Reversed',
                'reading': 'Reading',
                'dos': '✅ Do',
                'donts': '❌ Avoid',
                'study': 'Study, plan, organize',
                'avoid': 'Impulsive decisions, big investments, arguments',
                'quote': '"A positive mindset is the best fortune"',
            }
        }
    
    def t(self, key: str) -> str:
        """获取翻译"""
        return self.translations.get(self.lang, {}).get(key, key)
    
    @staticmethod
    def detect_language(text: str) -> str:
        """
        检测文本语言
        返回 'zh' 或 'en'
        """
        if not text:
            return 'zh'
        
        # 检查是否包含中文字符
        for char in text:
            if '\u4e00' <= char <= '\u9fff':
                return 'zh'
        
        return 'en'


# 英文版星座名
WESTERN_NAMES_EN = {
    'aries': 'Aries ♈',
    'taurus': 'Taurus ♉',
    'gemini': 'Gemini ♊',
    'cancer': 'Cancer ♋',
    'leo': 'Leo ♌',
    'virgo': 'Virgo ♍',
    'libra': 'Libra ♎',
    'scorpio': 'Scorpio ♏',
    'sagittarius': 'Sagittarius ♐',
    'capricorn': 'Capricorn ♑',
    'aquarius': 'Aquarius ♒',
    'pisces': 'Pisces ♓'
}

# 英文版五行
WUXING_EN = {
    '金': 'Metal',
    '木': 'Wood',
    '水': 'Water',
    '火': 'Fire',
    '土': 'Earth'
}

# 英文版元素
ELEMENTS_EN = {
    'fire': 'Fire 🔥',
    'earth': 'Earth 🌍',
    'air': 'Air 💨',
    'water': 'Water 💧'
}

# 英文版运势模板
HOROSCOPE_TEMPLATES_EN = {
    'general': [
        "Energy is high today, perfect for starting new projects",
        "Patience is needed, wait for the right timing",
        "Social connections are active, helpful people around",
        "Financial fluctuations, be cautious with investments",
        "Romance is sweet, good time to express feelings",
        "Work pressure is high, remember to rest",
        "Creative inspiration is flowing, seize the opportunity",
        "Health needs attention, avoid staying up late"
    ],
    'career': [
        "Challenges ahead, but you have the ability to handle them",
        "Leadership recognizes your performance, promotion coming",
        "Teamwork is smooth, projects progressing well",
        "Avoid major decisions, listen to others' opinions",
        "New opportunities appearing, be brave to try"
    ],
    'love': [
        "Singles have strong romance luck, attend social events",
        "Couples experience warming feelings, good for dates",
        "Communication is key, avoid misunderstandings",
        "Old flames may rekindle, handle rationally",
        "Family harmony, enjoy warm moments"
    ],
    'wealth': [
        "Stable income, cautious with speculative investments",
        "Unexpected money may come, but don't splurge",
        "Think thrice before investing, avoid high risks",
        "Financial planning is important, start saving",
        "Large expenses possible, prepare in advance"
    ],
    'health': [
        "Good mental state, maintain exercise habits",
        "Watch digestive health, eat light",
        "Minor cold possible, dress warmly",
        "Sleep quality needs improvement",
        "Good for outdoor activities, connect with nature"
    ]
}

# 英文版性格描述
PERSONALITIES_EN = {
    '金': '⚔️ Decisive and righteous, natural leadership, determined',
    '木': '🌳 Kind and creative, good at growth, compassionate',
    '水': '💧 Intelligent and flexible, good communicator, adaptable',
    '火': '🔥 Passionate and positive, influential, action-oriented',
    '土': '🏔️ Steady and reliable, trustworthy, patient'
}

# 英文版格局
PATTERNS_EN = {
    '金': 'Metal Pattern - Suitable for finance, law, management',
    '木': 'Wood Pattern - Suitable for education, culture, arts',
    '水': 'Water Pattern - Suitable for trade, logistics, consulting',
    '火': 'Fire Pattern - Suitable for performance, marketing, PR',
    '土': 'Earth Pattern - Suitable for real estate, agriculture, construction'
}

# 英文版幸运色
LUCKY_COLORS_EN = {
    '金': 'White, Gold, Silver',
    '木': 'Green, Cyan, Emerald',
    '水': 'Black, Blue, Gray',
    '火': 'Red, Purple, Pink',
    '土': 'Yellow, Brown, Coffee'
}

# 英文版塔罗牌
TAROT_CARDS_EN = {
    '愚人': 'The Fool',
    '魔术师': 'The Magician',
    '女祭司': 'The High Priestess',
    '皇后': 'The Empress',
    '皇帝': 'The Emperor',
    '教皇': 'The Hierophant',
    '恋人': 'The Lovers',
    '战车': 'The Chariot',
    '力量': 'Strength',
    '隐士': 'The Hermit',
    '命运之轮': 'Wheel of Fortune',
    '正义': 'Justice',
    '倒吊人': 'The Hanged Man',
    '死神': 'Death',
    '节制': 'Temperance',
    '恶魔': 'The Devil',
    '塔': 'The Tower',
    '星星': 'The Star',
    '月亮': 'The Moon',
    '太阳': 'The Sun',
    '审判': 'Judgement',
    '世界': 'The World'
}

# 英文版塔罗牌意
TAROT_MEANINGS_EN = {
    'The Fool': {'upright': 'New beginnings, adventure, innocence', 'reversed': 'Recklessness, foolishness, excessive risk'},
    'The Magician': {'upright': 'Creativity, willpower, manifestation', 'reversed': 'Deception, manipulation, lack of confidence'},
    'The High Priestess': {'upright': 'Intuition, mystery, subconscious', 'reversed': 'Secrets, disconnection, blocked intuition'},
    'The Empress': {'upright': 'Abundance, fertility, creativity', 'reversed': 'Dependence, emptiness, blocked creativity'},
    'The Emperor': {'upright': 'Authority, structure, fatherhood', 'reversed': 'Tyranny, rigidity, abuse of power'},
    'The Hierophant': {'upright': 'Tradition, faith, guidance', 'reversed': 'Rebellion, non-conformity, breaking rules'},
    'The Lovers': {'upright': 'Love, choice, harmony', 'reversed': 'Disharmony, wrong choice, separation'},
    'The Chariot': {'upright': 'Willpower, victory, determination', 'reversed': 'Loss of control, failure, lack of direction'},
    'Strength': {'upright': 'Courage, patience, inner strength', 'reversed': 'Weakness, doubt, lack of confidence'},
    'The Hermit': {'upright': 'Introspection, solitude, seeking truth', 'reversed': 'Loneliness, isolation, lost direction'},
    'Wheel of Fortune': {'upright': 'Destiny, cycles, turning points', 'reversed': 'Bad luck, stagnation, resisting change'},
    'Justice': {'upright': 'Justice, truth, cause and effect', 'reversed': 'Injustice, dishonesty, avoiding responsibility'},
    'The Hanged Man': {'upright': 'Sacrifice, new perspective, waiting', 'reversed': 'Stagnation, resistance, unnecessary sacrifice'},
    'Death': {'upright': 'Endings, transformation, new beginnings', 'reversed': 'Resisting change, stagnation, fear'},
    'Temperance': {'upright': 'Balance, moderation, patience', 'reversed': 'Extremes, imbalance, excess'},
    'The Devil': {'upright': 'Bondage, desire, materialism', 'reversed': 'Release, breaking free, regaining control'},
    'The Tower': {'upright': 'Sudden change, awakening, destruction', 'reversed': 'Avoiding disaster, delaying change, fear'},
    'The Star': {'upright': 'Hope, inspiration, serenity', 'reversed': 'Despair, loss of faith, lack of inspiration'},
    'The Moon': {'upright': 'Illusion, fear, subconscious', 'reversed': 'Clarity, truth revealed, releasing fear'},
    'The Sun': {'upright': 'Joy, success, vitality', 'reversed': 'Temporary depression, lack of energy'},
    'Judgement': {'upright': 'Awakening, rebirth, inner calling', 'reversed': 'Self-doubt, refusing to awaken'},
    'The World': {'upright': 'Completion, achievement, fulfillment', 'reversed': 'Incompletion, lack of closure'}
}

# 英文版配对解读
COMPATIBILITY_DESC_EN = {
    ('fire', 'fire'): (85, "Sparks flying, full of passion"),
    ('fire', 'earth'): (70, "Complementary but need磨合"),
    ('fire', 'air'): (90, "Air fuels fire, best partners"),
    ('fire', 'water'): (60, "Fire and water don't mix, challenging"),
    ('earth', 'earth'): (80, "Solid as a rock, but lacks passion"),
    ('earth', 'air'): (65, "Different values"),
    ('earth', 'water'): (85, "Water nourishes earth, supportive"),
    ('air', 'air'): (75, "Intellectual碰撞, but may be flighty"),
    ('air', 'water'): (70, "Rational and emotional交织"),
    ('water', 'water'): (88, "Deeply emotional, spiritually connected")
}
