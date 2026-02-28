"""
Tests for Fortune Teller Skill
"""

import sys
sys.path.insert(0, '/root/clawd/skills/fortune-teller')

from datetime import datetime
from src.bazi import BaZiCalculator
from src.zodiac import ZodiacEngine
from src.tarot import TarotEngine


def test_bazi():
    """测试八字计算"""
    print("=== 测试八字计算 ===")
    calc = BaZiCalculator()
    
    # 测试日期: 1990年5月20日 8:30
    test_date = datetime(1990, 5, 20, 8, 30)
    chart = calc.calculate(test_date)
    
    print(f"出生时间: {test_date}")
    print(f"八字: {chart}")
    
    # 五行分析
    wuxing = calc.get_wuxing_analysis(chart)
    print(f"\n五行统计: {wuxing['counts']}")
    print(f"主导: {wuxing['dominant']}, 偏弱: {wuxing['weak']}")
    
    assert len(str(chart).split()) == 4, "八字应该有4柱"
    print("✅ 八字测试通过")


def test_zodiac():
    """测试星座运势"""
    print("\n=== 测试星座运势 ===")
    engine = ZodiacEngine()
    
    # 测试日期转星座
    sign = engine.get_sign_by_date(8, 15)
    assert sign == 'leo', "8月15日应该是狮子座"
    print(f"8月15日星座: {engine.WESTERN_NAMES_CN[sign]}")
    
    # 测试运势生成
    fortune = engine.get_daily_horoscope('leo')
    assert 'score' in fortune, "运势应该包含分数"
    assert fortune['sign'] == 'leo', "星座应该匹配"
    print(f"\n狮子座今日运势:")
    print(engine.format_horoscope(fortune))
    print("✅ 星座测试通过")


def test_tarot():
    """测试塔罗牌"""
    print("\n=== 测试塔罗牌 ===")
    engine = TarotEngine()
    
    # 测试抽牌
    cards = engine.draw(3)
    assert len(cards) == 3, "应该抽出3张牌"
    print(f"抽出的牌:")
    for card in cards:
        status = "逆位" if card['is_reversed'] else "正位"
        print(f"  - {card['name_cn']} ({status})")
    
    # 测试三张牌阵
    spread = engine.draw_three_card()
    assert len(spread['cards']) == 3, "三张牌阵应该有3张牌"
    print(f"\n三张牌阵类型: {spread['type']}")
    
    print("✅ 塔罗测试通过")


def test_compatibility():
    """测试配对分析"""
    print("\n=== 测试配对分析 ===")
    engine = ZodiacEngine()
    
    result = engine.get_compatibility('leo', 'libra')
    assert 'score' in result, "结果应该包含匹配度"
    assert result['sign1'] == '狮子座', "应该返回中文星座名"
    
    print(f"{result['sign1']} x {result['sign2']}")
    print(f"匹配度: {result['score']}%")
    print(f"解读: {result['description']}")
    print("✅ 配对测试通过")


if __name__ == '__main__':
    test_bazi()
    test_zodiac()
    test_tarot()
    test_compatibility()
    
    print("\n" + "="*50)
    print("✅ 所有测试通过!")
    print("="*50)
