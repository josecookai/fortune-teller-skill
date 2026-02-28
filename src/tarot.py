"""
Tarot Card Engine
塔罗牌占卜引擎
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
import random


@dataclass
class TarotCard:
    """塔罗牌"""
    name: str
    name_cn: str
    number: int
    suit: str  # 'major', 'cups', 'wands', 'swords', 'pentacles'
    upright_meaning: str
    reversed_meaning: str
    keywords: List[str]


class TarotEngine:
    """塔罗牌引擎"""
    
    def __init__(self):
        self.cards = self._init_cards()
    
    def _init_cards(self) -> List[TarotCard]:
        """初始化塔罗牌"""
        cards = []
        
        # 大阿尔卡纳 (22张)
        major_arcana = [
            (0, 'The Fool', '愚人', '新的开始，冒险，纯真', '鲁莽，愚蠢，冒险过度', ['新的开始', '冒险', '纯真', '自由']),
            (1, 'The Magician', '魔术师', '创造力，意志力，显化', '欺骗，操控，缺乏自信', ['创造力', '意志力', '显化', '技巧']),
            (2, 'The High Priestess', '女祭司', '直觉，神秘，潜意识', '秘密，疏离，直觉受阻', ['直觉', '神秘', '智慧', '潜意识']),
            (3, 'The Empress', '皇后', '丰饶，母性，创造力', '依赖，空虚，创造力受阻', ['丰饶', '母性', '创造力', '自然']),
            (4, 'The Emperor', '皇帝', '权威，结构，父性', '专制，僵化，滥用权力', ['权威', '结构', '稳定', '控制']),
            (5, 'The Hierophant', '教皇', '传统，信仰，指导', '反叛，非传统，打破规则', ['传统', '信仰', '指导', '教育']),
            (6, 'The Lovers', '恋人', '爱情，选择，和谐', '不和谐，错误选择，分离', ['爱情', '选择', '和谐', '价值观']),
            (7, 'The Chariot', '战车', '意志力，胜利，决心', '失控，失败，缺乏方向', ['意志力', '胜利', '决心', '前进']),
            (8, 'Strength', '力量', '勇气，耐心，内在力量', '软弱，怀疑，缺乏自信', ['勇气', '耐心', '内在力量', '同情心']),
            (9, 'The Hermit', '隐士', '内省，独处，寻求真理', '孤独，隔离，迷失方向', ['内省', '独处', '智慧', '指引']),
            (10, 'Wheel of Fortune', '命运之轮', '命运，周期，转折点', '厄运，停滞，抗拒改变', ['命运', '周期', '转折点', '机遇']),
            (11, 'Justice', '正义', '公正，真理，因果', '不公，不诚实，逃避责任', ['公正', '真理', '因果', '责任']),
            (12, 'The Hanged Man', '倒吊人', '牺牲，新视角，等待', '停滞，抗拒，不必要的牺牲', ['牺牲', '新视角', '等待', '放下']),
            (13, 'Death', '死神', '结束，转变，新生', '抗拒改变，停滞，恐惧', ['结束', '转变', '新生', '放下']),
            (14, 'Temperance', '节制', '平衡，调和，耐心', '极端，失衡，过度', ['平衡', '调和', '耐心', '适度']),
            (15, 'The Devil', '恶魔', '束缚，欲望，物质主义', '释放，摆脱束缚，重获自由', ['束缚', '欲望', '成瘾', '物质主义']),
            (16, 'The Tower', '塔', '突然改变，觉醒，破坏', '避免灾难，拖延改变，恐惧', ['突然改变', '觉醒', '破坏', '启示']),
            (17, 'The Star', '星星', '希望，灵感，宁静', '绝望，失去信心，缺乏灵感', ['希望', '灵感', '宁静', '指引']),
            (18, 'The Moon', '月亮', '幻觉，恐惧，潜意识', '澄清，真相大白，释放恐惧', ['幻觉', '恐惧', '潜意识', '直觉']),
            (19, 'The Sun', '太阳', '快乐，成功，活力', '暂时的抑郁，缺乏活力', ['快乐', '成功', '活力', '清晰']),
            (20, 'Judgement', '审判', '觉醒，重生，内在呼唤', '自我怀疑，拒绝觉醒', ['觉醒', '重生', '内在呼唤', '宽恕']),
            (21, 'The World', '世界', '完成，成就，圆满', '未完成，缺乏 Closure', ['完成', '成就', '圆满', '整合']),
        ]
        
        for num, name_en, name_cn, upright, reversed_meaning, keywords in major_arcana:
            cards.append(TarotCard(
                name=name_en,
                name_cn=name_cn,
                number=num,
                suit='major',
                upright_meaning=upright,
                reversed_meaning=reversed_meaning,
                keywords=keywords
            ))
        
        return cards
    
    def draw(self, num_cards: int = 3, allow_reversed: bool = True) -> List[Dict]:
        """
        抽牌
        
        Args:
            num_cards: 抽几张牌
            allow_reversed: 是否允许逆位
        """
        drawn = random.sample(self.cards, num_cards)
        
        result = []
        for card in drawn:
            is_reversed = allow_reversed and random.random() < 0.15  # 15% 概率逆位
            
            result.append({
                'name': card.name,
                'name_cn': card.name_cn,
                'number': card.number,
                'suit': card.suit,
                'is_reversed': is_reversed,
                'meaning': card.reversed_meaning if is_reversed else card.upright_meaning,
                'keywords': card.keywords,
                'position': len(result) + 1
            })
        
        return result
    
    def draw_celtic_cross(self) -> Dict:
        """
        凯尔特十字牌阵（经典10张牌阵）
        
        位置含义:
        1. 现状 - 当前情况
        2. 挑战 - 面临的阻碍
        3. 基础 - 问题的根源
        4. 过去 - 近期影响
        5.  crown - 最好结果/目标
        6. 未来 - 近期发展
        7. 自我 - 你的态度
        8. 环境 - 外部影响
        9. 希望/恐惧 - 内心真实
        10. 结果 - 最终 outcome
        """
        positions = [
            "现状 - 你当前的情况",
            "挑战 - 你面临的阻碍",
            "基础 - 问题的根源",
            "过去 - 近期影响你的因素",
            "目标 - 你期望的最好结果",
            "未来 - 即将发生的事",
            "自我 - 你对这件事的态度",
            "环境 - 外部影响你的人/事",
            "希望/恐惧 - 你内心深处的真实",
            "结果 - 如果按照当前趋势发展"
        ]
        
        cards = self.draw(10)
        
        for i, card in enumerate(cards):
            card['position_name'] = positions[i]
        
        return {
            'spread': '凯尔特十字',
            'cards': cards
        }
    
    def draw_three_card(self, reading_type: str = 'general') -> Dict:
        """
        三张牌阵（简单快速）
        
        Args:
            reading_type: 'general' (过去/现在/未来), 'situation' (情况/行动/结果)
        """
        spreads = {
            'general': ['过去', '现在', '未来'],
            'situation': ['现状', '建议', '结果'],
            'relationship': ['你', '关系', '对方'],
            'career': ['当前工作', '发展机会', '最终结果']
        }
        
        positions = spreads.get(reading_type, spreads['general'])
        cards = self.draw(3)
        
        for i, card in enumerate(cards):
            card['position_name'] = positions[i]
        
        return {
            'spread': '三张牌阵',
            'type': reading_type,
            'cards': cards
        }
    
    def interpret(self, spread: Dict, question: Optional[str] = None) -> str:
        """生成解读"""
        cards = spread['cards']
        
        lines = [
            f"🔮 {spread['spread']}",
            ""
        ]
        
        if question:
            lines.append(f"❓ 你的问题: {question}")
            lines.append("")
        
        for card in cards:
            position = card['position_name']
            name = card['name_cn']
            status = "逆位" if card['is_reversed'] else "正位"
            meaning = card['meaning']
            
            emoji = "🃏" if not card['is_reversed'] else "🙃"
            
            lines.append(f"{emoji} 第{card['position']}位 - {position}")
            lines.append(f"   {name} ({status})")
            lines.append(f"   💡 {meaning}")
            lines.append("")
        
        # 总结
        lines.append("✨ 综合解读:")
        
        # 根据牌面生成简单总结
        upright_count = sum(1 for c in cards if not c['is_reversed'])
        major_count = sum(1 for c in cards if c['suit'] == 'major')
        
        if upright_count == len(cards):
            lines.append("   所有牌都是正位，能量顺畅流动，事情会相对顺利发展。")
        elif upright_count == 0:
            lines.append("   多张逆位牌出现，可能代表内在阻碍或延迟，需要更多耐心。")
        else:
            lines.append(f"   正逆位混合，显示事情有起伏，需要灵活应对。")
        
        if major_count >= 2:
            lines.append("   大阿尔卡纳牌较多，这是重要的人生课题，影响深远。")
        
        return "\n".join(lines)


# 测试
if __name__ == "__main__":
    engine = TarotEngine()
    
    print("=== 三张牌占卜 ===")
    spread = engine.draw_three_card('general')
    print(engine.interpret(spread, "我今年的事业发展如何？"))
    
    print("\n\n=== 凯尔特十字 ===")
    cross = engine.draw_celtic_cross()
    print(engine.interpret(cross))
