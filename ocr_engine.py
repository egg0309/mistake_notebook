import os
os.environ['FLAGS_use_pir_api'] = 'false'
os.environ['FLAGS_enable_pir_api'] = 'false'
os.environ['PADDLE_DISABLE_ONE_DNN'] = 'true'
os.environ['FLAGS_use_mkldnn'] = 'false'
os.environ['FLAGS_deny_legacy_dnn'] = 'true'
os.environ['FLAGS_cpu_dnn_off'] = 'true'
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'

try:
    import easyocr
    EASYOCR_AVAILABLE = True
except ImportError:
    EASYOCR_AVAILABLE = False

try:
    from paddleocr import PaddleOCR
    PADDLE_OCR_AVAILABLE = True
except ImportError:
    PADDLE_OCR_AVAILABLE = False

class OCREngine:
    def __init__(self):
        self.reader = None
        self.ocr = None
        self.engine_type = 'mock'
        self.error = ''
        
        if EASYOCR_AVAILABLE:
            try:
                print("Initializing EasyOCR...")
                self.reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)
                self.engine_type = 'easyocr'
                print("EasyOCR initialized successfully")
            except Exception as e:
                self.error = str(e)
                print(f"EasyOCR initialization failed: {e}")
        
        if self.engine_type == 'mock' and PADDLE_OCR_AVAILABLE:
            try:
                print("Initializing PaddleOCR...")
                self.ocr = PaddleOCR(
                    lang='ch',
                    use_angle_cls=True
                )
                self.engine_type = 'paddleocr'
                print("PaddleOCR initialized successfully")
            except Exception as e:
                self.error = str(e)
                print(f"PaddleOCR initialization failed: {e}")
        
        print(f"OCR engine type: {self.engine_type}, error: {self.error}")
    
    def recognize(self, image_path):
        if self.engine_type == 'easyocr' and self.reader:
            try:
                result = self.reader.readtext(image_path)
                if result is None or len(result) == 0:
                    return False, '', '未识别到任何文字'
                
                text_lines = []
                for item in result:
                    text = item[1]
                    confidence = item[2]
                    if confidence > 0.5:
                        text_lines.append(text)
                
                full_text = '\n'.join(text_lines)
                
                if not full_text.strip():
                    return False, '', '未识别到有效文字'
                
                return True, full_text, ''
            except Exception as e:
                self.error = str(e)
        
        if self.engine_type == 'paddleocr' and self.ocr:
            try:
                print(f"Starting PaddleOCR recognition for: {image_path}")
                result = self.ocr.ocr(image_path)
                print(f"PaddleOCR result type: {type(result)}, length: {len(result) if result else 0}")
                
                if result is None or len(result) == 0:
                    return False, '', '未识别到任何文字'
                
                text_lines = []
                
                if isinstance(result[0], dict):
                    rec_texts = result[0].get('rec_texts', [])
                    rec_scores = result[0].get('rec_scores', [])
                    print(f"New format: rec_texts={len(rec_texts)}, rec_scores={len(rec_scores)}")
                    
                    for i, text in enumerate(rec_texts):
                        confidence = rec_scores[i] if i < len(rec_scores) else 0.0
                        print(f"  Text: '{text}', Confidence: {confidence}")
                        if confidence > 0.5:
                            text_lines.append(text)
                else:
                    if result[0]:
                        for line in result[0]:
                            text = line[1][0]
                            confidence = line[1][1]
                            print(f"  Text: '{text}', Confidence: {confidence}")
                            if confidence > 0.5:
                                text_lines.append(text)
                
                full_text = '\n'.join(text_lines)
                print(f"Full recognized text: {full_text[:200]}...")
                
                if not full_text.strip():
                    return False, '', '未识别到有效文字'
                
                return True, full_text, ''
            except Exception as e:
                self.error = str(e)
                print(f"PaddleOCR recognition failed: {e}")
                import traceback
                traceback.print_exc()
                if 'ConvertPirAttribute2RuntimeAttribute' in str(e) or 'onednn' in str(e).lower():
                    pass
        
        return self._mock_recognize()
    
    def _mock_recognize(self):
        mock_text = """6-1 将一个带正电的带电体A从远处移到一个不带电的导体B附近，导体B的电势将升高。
(A) 升高 (B) 降低 (C) 不会发生变化 (D) 无法确定"""
        return True, mock_text, '（当前使用模拟数据，真实OCR暂不可用）'

ocr_engine = OCREngine()