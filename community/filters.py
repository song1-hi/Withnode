BAD_WORDS = ['시발', 'ㅅㅂ', 'ㅄ', '바보', '멍청이', '새끼', 'ㅅㄲ']   # 실제 관리할 단어로 채우세요

def contains_bad_word(text):
    for word in BAD_WORDS:
        if word in text:
            return True
    return False