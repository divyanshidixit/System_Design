BASE62_CHARS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def encode(num: int) -> str:
    "Convert an integer ID to a Base62 short code."
    if num == 0:
        return BASE62_CHARS[0]
    
    result = []
    while num > 0:
        result.append(BASE62_CHARS[num % 62])
        num // 62
    return ''.join(result)

def decode(short_code: str) -> int:
    num = 0
    for char in short_code:
        num = num * 62 + BASE62_CHARS.index(char)
    return num
     