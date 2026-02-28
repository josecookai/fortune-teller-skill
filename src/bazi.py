"""
BaZi (八字) Calculator - Chinese Astrology Engine
基于传统八字命理学的计算引擎
"""

from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class BaZiPillar:
    """八字柱（天干+地支）"""
    gan: str      # 天干
    zhi: str      # 地支
    
    def __str__(self):
        return f"{self.gan}{self.zhi}"


@dataclass
class BaZiChart:
    """完整八字命盘"""
    year: BaZiPillar    # 年柱
    month: BaZiPillar   # 月柱
    day: BaZiPillar     # 日柱
    hour: BaZiPillar    # 时柱
    
    def __str__(self):
        return f"{self.year} {self.month} {self.day} {self.hour}"
    
    def to_dict(self) -> Dict:
        return {
            'year': str(self.year),
            'month': str(self.month),
            'day': str(self.day),
            'hour': str(self.hour),
            'full': str(self)
        }


class BaZiCalculator:
    """八字计算器"""
    
    # 天干 (10个)
    TIAN_GAN = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
    
    # 地支 (12个)
    DI_ZHI = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']
    
    # 生肖
    SHENG_XIAO = ['鼠', '牛', '虎', '兔', '龙', '蛇', '马', '羊', '猴', '鸡', '狗', '猪']
    
    # 五行
    WUXING = {
        '甲': '木', '乙': '木',
        '丙': '火', '丁': '火',
        '戊': '土', '己': '土',
        '庚': '金', '辛': '金',
        '壬': '水', '癸': '水',
        '子': '水', '丑': '土', '寅': '木', '卯': '木',
        '辰': '土', '巳': '火', '午': '火', '未': '土',
        '申': '金', '酉': '金', '戌': '土', '亥': '水'
    }
    
    # 干支纪年起始点（1900年）
    BASE_YEAR = 1900
    BASE_GAN_INDEX = 6   # 1900年是庚子年
    BASE_ZHI_INDEX = 0   # 子
    
    def __init__(self):
        pass
    
    def calculate(self, birth_datetime: datetime) -> BaZiChart:
        """
        计算八字
        
        Args:
            birth_datetime: 出生日期时间（需包含时区或假定为北京时间）
        
        Returns:
            BaZiChart: 八字命盘
        """
        year = birth_datetime.year
        month = birth_datetime.month
        day = birth_datetime.day
        hour = birth_datetime.hour
        
        # 计算年柱（立春为分界）
        year_pillar = self._calculate_year_pillar(year, month, day)
        
        # 计算月柱
        month_pillar = self._calculate_month_pillar(year_pillar.gan, month)
        
        # 计算日柱（需要复杂公式或查表）
        day_pillar = self._calculate_day_pillar(year, month, day)
        
        # 计算时柱
        hour_pillar = self._calculate_hour_pillar(day_pillar.gan, hour)
        
        return BaZiChart(
            year=year_pillar,
            month=month_pillar,
            day=day_pillar,
            hour=hour_pillar
        )
    
    def _calculate_year_pillar(self, year: int, month: int, day: int) -> BaZiPillar:
        """计算年柱"""
        # 以立春（约2月4日）为年分界
        if month < 2 or (month == 2 and day < 4):
            year -= 1
        
        # 计算干支
        offset = year - self.BASE_YEAR
        gan_index = (self.BASE_GAN_INDEX + offset) % 10
        zhi_index = (self.BASE_ZHI_INDEX + offset) % 12
        
        return BaZiPillar(
            gan=self.TIAN_GAN[gan_index],
            zhi=self.DI_ZHI[zhi_index]
        )
    
    def _calculate_month_pillar(self, year_gan: str, month: int) -> BaZiPillar:
        """计算月柱（简化版，正月从寅开始）"""
        # 年干决定月干的起始
        year_gan_index = self.TIAN_GAN.index(year_gan)
        
        # 甲己之年丙作首，乙庚之岁戊为头...
        month_gan_starts = {
            0: 2,  # 甲 -> 丙
            5: 2,  # 己 -> 丙
            1: 4,  # 乙 -> 戊
            6: 4,  # 庚 -> 戊
            2: 6,  # 丙 -> 庚
            7: 6,  # 辛 -> 庚
            3: 8,  # 丁 -> 壬
            8: 8,  # 壬 -> 壬
            4: 0,  # 戊 -> 甲
            9: 0,  # 癸 -> 甲
        }
        
        start_gan = month_gan_starts.get(year_gan_index, 0)
        
        # 正月（寅月）为第一个月
        month_index = (month + 1) % 12  # 调整为寅月开始
        if month_index < 2:
            month_index += 12
        month_index -= 2
        
        gan_index = (start_gan + month_index) % 10
        zhi_index = (2 + month_index) % 12  # 寅是索引2
        
        return BaZiPillar(
            gan=self.TIAN_GAN[gan_index],
            zhi=self.DI_ZHI[zhi_index]
        )
    
    def _calculate_day_pillar(self, year: int, month: int, day: int) -> BaZiPillar:
        """
        计算日柱（使用蔡勒公式近似计算）
        注：精确计算需要查万年历表
        """
        # 基准日：1900年1月31日是甲子日
        base_date = datetime(1900, 1, 31)
        target_date = datetime(year, month, day)
        
        days_diff = (target_date - base_date).days
        
        gan_index = (0 + days_diff) % 10
        zhi_index = (0 + days_diff) % 12
        
        return BaZiPillar(
            gan=self.TIAN_GAN[gan_index],
            zhi=self.DI_ZHI[zhi_index]
        )
    
    def _calculate_hour_pillar(self, day_gan: str, hour: int) -> BaZiPillar:
        """计算时柱"""
        # 时辰对应（23-1点子时，1-3点丑时...）
        zhi_index = ((hour + 1) // 2) % 12
        
        # 日干决定时干起始
        day_gan_index = self.TIAN_GAN.index(day_gan)
        
        # 甲己还加甲，乙庚丙作初...
        hour_gan_starts = {
            0: 0,  # 甲 -> 甲
            5: 0,  # 己 -> 甲
            1: 2,  # 乙 -> 丙
            6: 2,  # 庚 -> 丙
            2: 4,  # 丙 -> 戊
            7: 4,  # 辛 -> 戊
            3: 6,  # 丁 -> 庚
            8: 6,  # 壬 -> 庚
            4: 8,  # 戊 -> 壬
            9: 8,  # 癸 -> 壬
        }
        
        start_gan = hour_gan_starts.get(day_gan_index, 0)
        gan_index = (start_gan + zhi_index) % 10
        
        return BaZiPillar(
            gan=self.TIAN_GAN[gan_index],
            zhi=self.DI_ZHI[zhi_index]
        )
    
    def get_shengxiao(self, birth_year: int) -> str:
        """获取生肖"""
        # 1900年是鼠年
        index = (birth_year - 1900) % 12
        return self.SHENG_XIAO[index]
    
    def get_wuxing_analysis(self, chart: BaZiChart) -> Dict:
        """五行分析"""
        elements = {'金': 0, '木': 0, '水': 0, '火': 0, '土': 0}
        
        for pillar in [chart.year, chart.month, chart.day, chart.hour]:
            elements[self.WUXING[pillar.gan]] += 1
            elements[self.WUXING[pillar.zhi]] += 1
        
        # 找出最强和最弱的五行
        max_element = max(elements, key=elements.get)
        min_element = min(elements, key=elements.get)
        
        return {
            'counts': elements,
            'dominant': max_element,
            'weak': min_element,
            'balance': self._assess_balance(elements)
        }
    
    def _assess_balance(self, elements: Dict[str, int]) -> str:
        """评估五行平衡"""
        counts = list(elements.values())
        avg = sum(counts) / len(counts)
        variance = sum((x - avg) ** 2 for x in counts) / len(counts)
        
        if variance < 1:
            return "五行平衡"
        elif variance < 2:
            return "略有偏颇"
        else:
            return "五行偏枯"
    
    def interpret(self, chart: BaZiChart) -> str:
        """
        生成八字解读（AI风格）
        """
        wuxing = self.get_wuxing_analysis(chart)
        
        interpretations = {
            '金': '刚毅果断，重义气，有领导力',
            '木': '仁慈宽厚，有创造力，善于成长',
            '水': '聪明灵活，善于交际，适应力强',
            '火': '热情积极，有感染力，行动力强',
            '土': '稳重踏实，诚信可靠，包容性强'
        }
        
        day_master = self.WUXING[chart.day.gan]
        
        return f"""
🎯 八字命盘: {chart}

🔥 日主: {chart.day.gan} ({day_master})
   性格特质: {interpretations.get(day_master, '独特个性')}

⚖️ 五行分析:
   金:{wuxing['counts']['金']} 木:{wuxing['counts']['木']} 水:{wuxing['counts']['水']} 火:{wuxing['counts']['火']} 土:{wuxing['counts']['土']}
   主导: {wuxing['dominant']} | 偏弱: {wuxing['weak']}
   平衡状态: {wuxing['balance']}

🐉 生肖: {self.get_shengxiao(2000)}  # 需要根据实际年份计算
        """.strip()


# 测试
if __name__ == "__main__":
    calculator = BaZiCalculator()
    
    # 测试: 1990年5月20日 8:30
    test_date = datetime(1990, 5, 20, 8, 30)
    chart = calculator.calculate(test_date)
    
    print("八字计算测试")
    print(f"出生时间: {test_date}")
    print(f"八字: {chart}")
    print()
    print(calculator.interpret(chart))
