def L(zh, en):
    """多語言文字：zh-Hant 與 en 都必須提供。"""
    return {"zh-Hant": zh, "en": en}


def fmt(*groups):
    """每個 group 是 "猜測 XAYB" 字串的串列；依給定順序串起來。"""
    clues = [c for g in groups for c in g]
    return f"{len(clues)}\n" + "".join(c + "\n" for c in clues)


# 以下線索都是對某個合法密碼實際計算出來的（另有幾組刻意設計成無解）
LEN4_A = ["60xA 0A2B", "9dA6 2A1B", "d$3A 1A1B"]
LEN4_B = ["!d9A 0A4B", "d!A9 2A2B", "Ad!9 0A4B"]
LEN4_C = ["Aa5! 2A2B", "a6y1 0A1B", "F4a! 2A0B"]
LEN4_D = ["5BEa 0A0B", "bz0A 1A2B", "bA0! 0A4B", "Ab!0 0A4B"]
LEN5_A = ["5d_aB 2A3B", "ad5B_ 3A2B", "zC#dY 0A1B", "d_5Ba 1A4B", "$_B68 0A2B"]
LEN5_B = ["Xx7ea 0A1B", "de_6Y 0A2B", "a6d0A 1A3B", "Aad64 0A4B", "d#Aa6 2A3B"]
LEN5_C = ["$#d0Z 0A3B", "C0E6x 0A2B", "d6#A0 1A4B", "6d0A# 1A4B", "0#6dC 2A2B", "0A_#6 1A3B"]
LEN6_A = ["dD!a@_ 1A4B", "a_d9@D 1A5B", "0B_z@a 0A3B", "Y1C!#f 0A0B", "D4d@9a 0A5B", "bx@y04 0A1B", "eayX6b 0A1B"]
LEN6_B = ["f3E9z_ 0A3B", "8Z692D 0A1B", "9dB_b3 0A6B", "3FC1A$ 0A1B", "_29F!d 1A2B", "ZdzcX7 0A1B",
          "$0FAya 0A0B", "076@5D 0A0B"]
LEN6_C = ["b!78Yf 0A1B", "D09EZ2 0A2B", "aCcAb7 0A0B", "1yBDd2 0A5B", "x89A$b 0A0B", "21dBDC 1A4B"]
LEN7_A = ["dbY@af$ 0A2B", "#1z0$7C 0A5B", "0B$#C1a 2A5B", "F0$1B#a 0A6B", "0$Da5B1 1A4B", "C10Ba$# 0A7B",
          "bdzC$f9 0A2B"]
LEN7_B = ["ADz86#a 0A2B", "@4Cc_d# 2A3B", "Y7@4BC# 0A5B", "dC8B4Y@ 0A6B", "4F8B1d# 1A4B", "9XeB8EA 0A2B"]
LEN7_C = ["@ad68b7 0A3B", "@dB896e 2A3B", "9Bd@236 0A7B", "@d9632B 2A5B", "d@9326B 0A7B", "dX8Ex6z 0A2B",
          "62cB@39 1A5B"]

SAMPLES = [
    {
        "input": fmt(LEN4_A),
        "explain": L("線索推得密碼是 d?A6。合法密碼一定要有特殊符號，而 d、A、6 都不是，所以 ? 必須是特殊符號；? 是 $ 時第三條線索會變成 2A1B，所以只剩 @ # ! _，依指定順序輸出。",
                     "The clues force the password to be d?A6. A valid password needs a special character, and d, A and 6 are not special, so ? must be one. With ? = $ the third clue would give 2A1B, so only @ # ! _ remain, printed in the given order."),
    },
    {
        "input": fmt(LEN4_D, LEN5_B),
        "explain": L("前 4 條線索是長度 4 的密碼，後 5 條是長度 5 的密碼，各自輸出一行，長度短的先輸出。",
                     "The first 4 clues are about the length-4 password and the last 5 about the length-5 password. Print one line for each length, shorter first."),
    },
]

HIDDEN = [
    {
        "label": L("某個長度沒有任何合法密碼", "No valid password exists for one length"),
        "kind": "edge",
        "input": fmt(["ABCD 4A0B"], LEN5_A),
        "hint": L("ABCD 只有大寫字母，不是合法密碼。某個長度找不到任何密碼時，那一行輸出 None。",
                  "ABCD has only uppercase letters, so it is not a valid password. When a length has no possible password, print None on its line."),
    },
    {
        "label": L("猜測裡有密碼不允許的字元", "Guesses contain characters that passwords cannot use"),
        "kind": "edge",
        "input": fmt(["Ze7# 0A0B", "Ex5_ 0A0B", "Bb2$ 4A0B"]),
        "hint": L("猜測可以含有 E、x、Z 這類密碼不會用到的字元，它們永遠不會相同，計算 A、B 時照常比對即可。",
                  "Guesses may contain characters such as E, x or Z that passwords never use. They simply never match; compute A and B as usual."),
    },
    {
        "label": L("長度 7 而且完全猜中", "Length 7 and an exact match"),
        "kind": "edge",
        "input": fmt(["Aa1@Bb2 7A0B"]),
    },
    {
        "label": L("只有部分候選符合字元種類規則", "Only some candidates satisfy the character-type rule"),
        "kind": "boundary",
        "input": fmt(["aA0@ 3A0B", "bcd1 0A0B"]),
        "hint": L("合法密碼必須同時有大寫、小寫、數字和特殊符號；把 a 換成數字雖然符合 3A0B，卻少了小寫字母。",
                  "A valid password needs an uppercase letter, a lowercase letter, a digit and a special character. Replacing a with a digit still gives 3A0B, but leaves no lowercase letter."),
    },
    {
        "label": L("答案很多，排序要照指定的字元順序", "Many answers that must follow the given character order"),
        "kind": "boundary",
        "input": fmt(LEN6_A),
        "hint": L("排序不是 ASCII 順序：大寫 A B C D 最前面，接著是小寫 a b c d，再來是數字，最後才是 @ # $ ! _。",
                  "The order is not ASCII: uppercase A B C D first, then lowercase a b c d, then digits, and @ # $ ! _ last."),
    },
    {
        "label": L("較長的密碼線索寫在前面", "Clues for the longer password come first"),
        "kind": "boundary",
        "input": fmt(LEN6_B, LEN4_B),
        "hint": L("輸出要依密碼長度由短到長，不是依照線索出現的順序。", "Output lines go by password length, shortest first, not by the order the clues appear."),
    },
    {
        "label": L("長度 5 的一般資料", "Regular data: length 5"),
        "kind": "normal",
        "input": fmt(LEN4_C, LEN5_C),
    },
    {
        "label": L("長度 6 與 7 的密碼", "Passwords of length 6 and 7"),
        "kind": "stress",
        "input": fmt(LEN6_C, LEN7_B),
        "hint": L("長度 7 的所有排列有十億種以上，不可能全部列出來。逐位建立密碼，每放一個字元就檢查還有沒有可能符合每一條線索，不可能就立刻換下一個字元。",
                  "There are over a billion arrangements of length 7, far too many to list. Build the password one character at a time, and as soon as a clue can no longer be satisfied, try the next character instead."),
    },
    {
        "label": L("長度 5、6、7 同時出現", "Lengths 5, 6 and 7 together"),
        "kind": "stress",
        "input": fmt(LEN7_C, LEN5_C, LEN6_B),
    },
    {
        "label": L("長度 7，答案有十幾個", "Length 7 with more than ten answers"),
        "kind": "stress",
        "input": fmt(LEN7_A),
    },
]
