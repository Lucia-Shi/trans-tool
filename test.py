# from deep_translator import GoogleTranslator

# text = "今天天气很好"
# print("EN:", GoogleTranslator(source='auto', target='en').translate(text))
# print("KO:", GoogleTranslator(source='auto', target='ko').translate(text))

from deep_translator import MyMemoryTranslator

text = "今天天气很好"
print("EN:", MyMemoryTranslator(source='zh-CN', target='en-US').translate(text))
print("KO:", MyMemoryTranslator(source='zh-CN', target='ko-KR').translate(text))
