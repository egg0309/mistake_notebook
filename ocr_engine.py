from paddleocr import PaddleOCR

class OCREngine:
    def __init__(self):
        try:
            self.ocr = PaddleOCR(
                use_angle_cls=True,
                lang='ch',
                show_log=False
            )
            self.error = ''
        except Exception as e:
            self.ocr = None
            self.error = str(e)
    
    def recognize(self, image_path):
        if not self.ocr:
            return False, '', f'OCR引擎初始化失败: {self.error}'
        
        try:
            result = self.ocr.ocr(image_path, cls=True)
            if result is None or len(result) == 0:
                return False, '', '未识别到任何文字'
            
            text_lines = []
            for line in result[0]:
                text = line[1][0]
                confidence = line[1][1]
                if confidence > 0.5:
                    text_lines.append(text)
            
            full_text = '\n'.join(text_lines)
            
            if not full_text.strip():
                return False, '', '未识别到有效文字'
            
            return True, full_text, ''
        except Exception as e:
            return False, '', f'OCR识别失败: {str(e)}'

ocr_engine = OCREngine()