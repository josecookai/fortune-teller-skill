"""
Western Zodiac & Chinese Zodiac Engine
西方星座 + 中国生肖运势引擎
"""

from datetime import datetime
from typing import Dict, List, Optional
import random


class ZodiacEngine:
    """星座运势引擎"""
    
    WESTERN_SIGNS = [
        'aries', 'taurus', 'gemini', 'cancer',
        'leo', 'virgo', 'libra', 'scorpio',
        'sagittarius', 'capricorn', 'aquarius', 'pisces'
    ]
    
    WESTERN_NAMES_CN = {
        'aries': '白羊座', 'taurus': '金牛座', 'gemini': '双子座',
        'cancer': '巨蟹座', 'leo': '狮子座', 'virgo': '处女座',
        'libra': '天秤座', 'scorpio': '天蝎座', 'sagittarius': '射手座',
        'capricorn': '摩羯座', 'aquarius': '水瓶座', 'pisces': '双鱼座'
    }
    
    CHINESE_ANIMALS = ['鼠', '牛', '虎', '兔', '龙', '蛇', '马', '羊', '猴', '鸡', '狗', '猪']
    
    def __init__(self):
        # 运势模板库
        self.templates = {
            'general': [
                "今日能量充沛，适合开展新计划",
                "需要保持耐心，静待时机成熟",
                "人际关系活跃，贵人运强",
                "财运有波动，谨慎投资理财",
                "感情甜蜜，适合表达心意",
                "工作压力较大，注意劳逸结合",
                "创意灵感迸发，把握创作良机",
                "健康需要关注，多休息少熬夜"
            ],
            'career': [
                "工作上可能遇到挑战，但你的能力足以应对",
                "领导赏识你的表现，升职加薪指日可待",
                "团队合作顺利，项目推进如期",
                "不宜做重大决策，多听取他人意见",
                "新机会出现，勇敢尝试"
            ],
            'love': [
                "单身者桃花运旺，多参加社交活动",
                "已有伴侣者感情升温，适合约会",
                "沟通是关键，避免误会",
                "旧情可能复燃，理性对待",
                "家庭和睦，享受温馨时光"
            ],
            'wealth': [
                "正财稳定，偏财谨慎",
                "有意外之财，但不宜挥霍",
                "投资需三思，避免高风险",
                "理财规划很重要，开始储蓄吧",
                "可能有大额支出，提前准备"
            ],
            'health': [
                "精神状态良好，保持运动习惯",
                "注意肠胃健康，饮食清淡",
                "可能有轻微感冒，多穿衣保暖",
                "睡眠质量需要改善",
                "适合户外活动，亲近自然"
            ]
        }
    
    def get_sign_by_date(self, month: int, day: int) -> str:
        """根据日期获取星座"""
        # 星座日期范围 (简化版)
        if (month == 3 and day >= 21) or (month == 4 and day <= 19):
            return 'aries'
        elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
            return 'taurus'
        elif (month == 5 and day >= 21) or (month == 6 and day <= 21):
            return 'gemini'
        elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
            return 'cancer'
        elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
            return 'leo'
        elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
            return 'virgo'
        elif (month == 9 and day >= 23) or (month == 10 and day <= 23):
            return 'libra'
        elif (month == 10 and day >= 24) or (month == 11 and day <= 22):
            return 'scorpio'
        elif (month == 11 and day >= 23) or (month == 12 and day <= 21):
            return 'sagittarius'
        elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
            return 'capricorn'
        elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
            return 'aquarius'
        else:
            return 'pisces'
    
    def get_daily_horoscope(self, sign: str, date: Optional[datetime] = None) -> Dict:
        """
        生成每日运势
        
        Args:
            sign: 星座英文或中文名
            date: 日期（默认今天）
        """
        if date is None:
            date = datetime.now()
        
        # 标准化星座名
        sign = sign.lower()
        if sign in self.WESTERN_NAMES_CN:
            sign_cn = self.WESTERN_NAMES_CN[sign]
        else:
            # 可能是中文，反转查找
            reverse_map = {v: k for k, v in self.WESTERN_NAMES_CN.items()}
            sign = reverse_map.get(sign, 'aries')
            sign_cn = self.WESTERN_NAMES_CN[sign]
        
        # 使用日期作为种子保证同一天结果一致
        random.seed(date.strftime('%Y-%m-%d') + sign)
        
        # 生成运势
        fortune = {
            'sign': sign,
            'sign_cn': sign_cn,
            'date': date.strftime('%Y-%m-%d'),
            'general': random.choice(self.templates['general']),
            'career': random.choice(self.templates['career']),
            'love': random.choice(self.templates['love']),
            'wealth': random.choice(self.templates['wealth']),
            'health': random.choice(self.templates['health']),
            'lucky_number': random.randint(1, 99),
            'lucky_color': random.choice(['红色', '蓝色', '绿色', '黄色', '紫色', '白色', '黑色', '粉色']),
            'lucky_direction': random.choice(['东', '南', '西', '北', '东南', '西南', '东北', '西北']),
            'score': {
                'overall': random.randint(60, 95),
                'career': random.randint(50, 100),
                'love': random.randint(50, 100),
                'wealth': random.randint(40, 95),
                'health': random.randint(60, 100)
            }
        }
        
        return fortune
    
    def format_horoscope(self, fortune: Dict) -> str:
        """格式化运势输出"""
        return f"""
🔮 {fortune['sign_cn']} ({fortune['sign'].capitalize()})
📅 {fortune['date']}

⭐ 综合运势: {fortune['score']['overall']}/100
   {fortune['general']}

💼 事业: {fortune['score']['career']}/100
   {fortune['career']}

💕 爱情: {fortune['score']['love']}/100
   {fortune['love']}

💰 财运: {fortune['score']['wealth']}/100
   {fortune['wealth']}

🏃 健康: {fortune['score']['health']}/100
   {fortune['health']}

🍀 幸运数字: {fortune['lucky_number']}
🎨 幸运颜色: {fortune['lucky_color']}
🧭 幸运方位: {fortune['lucky_direction']}
        """.strip()
    
    def get_compatibility(self, sign1: str, sign2: str) -> Dict:
        """
        星座配对分析
        """
        # 支持中文输入
        reverse_map = {v: k for k, v in self.WESTERN_NAMES_CN.items()}
        
        sign1_lower = sign1.lower()
        sign2_lower = sign2.lower()
        
        # 转换为英文
        if sign1_lower in reverse_map:
            sign1_en = reverse_map[sign1_lower]
        else:
            sign1_en = sign1_lower
            
        if sign2_lower in reverse_map:
            sign2_en = reverse_map[sign2_lower]
        else:
            sign2_en = sign2_lower
        
        # 元素分组
        elements = {
            'fire': ['aries', 'leo', 'sagittarius'],
            'earth': ['taurus', 'virgo', 'capricorn'],
            'air': ['gemini', 'libra', 'aquarius'],
            'water': ['cancer', 'scorpio', 'pisces']
        }
        
        # 找出元素
        elem1 = next((e for e, signs in elements.items() if sign1_en in signs), 'fire')
        elem2 = next((e for e, signs in elements.items() if sign2_en in signs), 'fire')
        
        # 计算匹配度
        compatibility_matrix = {
            ('fire', 'fire'): (85, "火花四溅，充满激情"),
            ('fire', 'earth'): (70, "互补但需要磨合"),
            ('fire', 'air'): (90, "风助火势，最佳拍档"),
            ('fire', 'water'): (60, "水火不容，挑战较大"),
            ('earth', 'earth'): (80, "稳如泰山，但缺乏激情"),
            ('earth', 'air'): (65, "价值观差异较大"),
            ('earth', 'water'): (85, "水润万物，滋养彼此"),
            ('air', 'air'): (75, "思维碰撞，但可能飘忽"),
            ('air', 'water'): (70, "感性理性交织"),
            ('water', 'water'): (88, "深情款款，心灵相通")
        }
        
        score, desc = compatibility_matrix.get(
            (elem1, elem2), 
            compatibility_matrix.get((elem2, elem1), (70, "需要更多了解"))
        )
        
        return {
            'sign1': self.WESTERN_NAMES_CN.get(sign1_en, sign1),
            'sign2': self.WESTERN_NAMES_CN.get(sign2_en, sign2),
            'score': score,
            'description': desc,
            'element1': elem1,
            'element2': elem2
        }


# 测试
if __name__ == "__main__":
    engine = ZodiacEngine()
    
    # 测试每日运势
    print("=== 狮子座今日运势 ===")
    fortune = engine.get_daily_horoscope('leo')
    print(engine.format_horoscope(fortune))
    
    print("\n=== 配对分析 ===")
    match = engine.get_compatibility('leo', 'libra')
    print(f"{match['sign1']} x {match['sign2']}: {match['score']}% - {match['description']}")
