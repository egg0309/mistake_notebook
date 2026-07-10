import jieba
import jieba.analyse
import os
from config import SUBJECTS, ERROR_TYPES, DIFFICULTY_LEVELS

class Analyzer:
    def __init__(self):
        jieba.initialize()
        stop_words_path = self._write_stop_words()
        jieba.analyse.set_stop_words(stop_words_path)
    
    def _get_stop_words(self):
        return [
            '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这',
            '题目', '问题', '答案', '解析', '解答', '已知', '求证', '求', '计算', '证明', '判断', '选择', '填空', '解答', '分析', '根据', '因为', '所以', '如果', '那么', '由于',
            '下列', '正确', '错误', '可能', '一定', '可以', '不能', '应该', '需要', '注意', '提示', '参考', '资料', '来源', '版权', '所有', '保留', '复制', '转载', '使用', '禁止'
        ]
    
    def _write_stop_words(self):
        import tempfile
        stop_words = self._get_stop_words()
        fd, path = tempfile.mkstemp(suffix='.txt', text=True)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                for word in stop_words:
                    f.write(word + '\n')
            return path
        except:
            return None
    
    def classify_subject(self, text):
        math_keywords = ['数学', '方程', '函数', '导数', '积分', '极限', '矩阵', '概率', '统计', '几何', '三角', '代数', '数列', '向量', '复数', '圆锥', '抛物线', '双曲线']
        english_keywords = ['英语', '单词', '语法', '阅读', '写作', '翻译', '完形', '填空', '选择', '听力', '词汇', '句型', '时态', '语态', '从句', '冠词', '介词', '名词', '动词']
        physics_keywords = ['物理', '力学', '电学', '光学', '热学', '能量', '动量', '力', '加速度', '速度', '位移', '磁场', '电场', '电流', '电压', '电阻', '功率', '功', '能']
        chinese_keywords = ['语文', '阅读', '写作', '作文', '诗歌', '文言文', '现代文', '小说', '散文', '议论文', '记叙文', '修辞手法', '语法', '词汇', '句子', '段落', '主旨', '中心']
        
        text_lower = text.lower()
        text_len = len(text)
        
        math_count = sum(1 for kw in math_keywords if kw in text)
        english_count = sum(1 for kw in english_keywords if kw in text)
        physics_count = sum(1 for kw in physics_keywords if kw in text)
        chinese_count = sum(1 for kw in chinese_keywords if kw in text)
        
        max_count = max(math_count, english_count, physics_count, chinese_count)
        
        if max_count > 0:
            if math_count == max_count:
                return '数学'
            elif english_count == max_count:
                return '英语'
            elif physics_count == max_count:
                return '物理'
            elif chinese_count == max_count:
                return '语文'
        
        if math_count > 0 or text.count('解') > 2 or text.count('答') > 2 or text.count('算') > 2:
            return '数学'
        
        if any(char.isalpha() and char.isupper() for char in text) and text_len > 10:
            english_ratio = sum(1 for char in text if char.isalpha()) / text_len
            if english_ratio > 0.3:
                return '英语'
        
        return '其他'
    
    def classify_error_type(self, text):
        calc_keywords = ['计算', '算错', '误算', '错算', '漏算', '多算', '少算', '小数点', '进位', '退位', '约分', '化简', '求值']
        concept_keywords = ['概念', '定义', '定理', '公式', '法则', '原理', '性质', '公理', '误解', '理解', '混淆']
        reading_keywords = ['审题', '题目', '条件', '已知', '忽略', '遗漏', '看错', '误解', '误读', '漏看']
        method_keywords = ['方法', '思路', '步骤', '策略', '技巧', '算法', '解法', '证明', '推导', '逻辑', '推理']
        
        calc_count = sum(1 for kw in calc_keywords if kw in text)
        concept_count = sum(1 for kw in concept_keywords if kw in text)
        reading_count = sum(1 for kw in reading_keywords if kw in text)
        method_count = sum(1 for kw in method_keywords if kw in text)
        
        max_count = max(calc_count, concept_count, reading_count, method_count)
        
        if max_count > 0:
            if calc_count == max_count:
                return '计算错误'
            elif concept_count == max_count:
                return '概念不清'
            elif reading_count == max_count:
                return '审题失误'
            elif method_count == max_count:
                return '方法不当'
        
        return '其他'
    
    def evaluate_difficulty(self, text):
        text_len = len(text)
        
        simple_keywords = ['填空', '选择', '判断', '基础', '简单', '入门', '容易']
        medium_keywords = ['解答', '计算', '应用', '综合', '中等', '一般']
        hard_keywords = ['证明', '推导', '复杂', '困难', '难题', '压轴', '竞赛']
        
        simple_count = sum(1 for kw in simple_keywords if kw in text)
        medium_count = sum(1 for kw in medium_keywords if kw in text)
        hard_count = sum(1 for kw in hard_keywords if kw in text)
        
        if hard_count > 0:
            return '困难'
        if simple_count > medium_count and simple_count > 0:
            return '简单'
        if text_len < 50:
            return '简单'
        if text_len > 200:
            return '困难'
        
        return '中等'
    
    def extract_keywords(self, text, top_n=5):
        try:
            keywords = jieba.analyse.extract_tags(text, topK=top_n, withWeight=False)
            return ', '.join(keywords[:top_n])
        except:
            words = jieba.lcut(text)
            stop_words = set(self._get_stop_words())
            words = [word for word in words if len(word) > 1 and word not in stop_words]
            return ', '.join(list(set(words))[:top_n])
    
    def analyze(self, text):
        subject = self.classify_subject(text)
        error_type = self.classify_error_type(text)
        difficulty = self.evaluate_difficulty(text)
        keywords = self.extract_keywords(text)
        
        return {
            'subject': subject,
            'error_type': error_type,
            'difficulty': difficulty,
            'keywords': keywords
        }

analyzer = Analyzer()