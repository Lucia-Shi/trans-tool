# from deep_translator import GoogleTranslator

# text = "今天天气很好"
# print("EN:", GoogleTranslator(source='auto', target='en').translate(text))
# print("KO:", GoogleTranslator(source='auto', target='ko').translate(text))

from deep_translator import MyMemoryTranslator

while True:
    text = input("输入句子（quit 退出）: ")
    if text == "quit":
        break
    en = MyMemoryTranslator(source='zh-CN', target='en-US').translate(text)
    ko = MyMemoryTranslator(source='zh-CN', target='ko-KR').translate(text)
    print("EN:", en)
    print("KO:", ko)

    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"{text}\t{en}\t{ko}\n")
