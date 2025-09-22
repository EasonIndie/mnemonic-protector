
import csv
import random
import os

# 定义文件名
BIP39_FILE = "bip39_english.txt"
CHINESE_CHARS_FILE = "chinese_characters.txt"
PASSWORD_TABLE_FILE = "password_table.csv"

def read_wordlist(filename):
    """从文件中读取词汇表"""
    if not os.path.exists(filename):
        print(f"错误: 文件 '{filename}' 不存在。")
        return None
    with open(filename, 'r', encoding='utf-8') as f:
        # 使用集合去除重复项，然后再转换回列表
        words = list(set(line.strip() for line in f if line.strip()))
    return words

def generate_password_table():
    """
    生成密码表：将随机打乱的BIP-39英文单词与汉字一一对应。
    """
    print("1. 正在加载单词和汉字列表...")
    english_words = read_wordlist(BIP39_FILE)
    chinese_chars = read_wordlist(CHINESE_CHARS_FILE)

    if english_words is None or chinese_chars is None:
        return

    print(f"BIP-39 英文单词数量: {len(english_words)}")
    print(f"汉字数量: {len(chinese_chars)}")

    if len(english_words) != 2048 or len(chinese_chars) < 2048:
        print("错误: 英文单词列表必须包含2048个单词，且汉字列表必须至少包含2048个字符。")
        print("请检查文件内容是否有误或重复。")
        return

    # 随机打乱英文单词列表的顺序
    random.shuffle(english_words)
    
    # 只取前2048个汉字与英文单词对应
    chinese_chars = chinese_chars[:2048]

    print(f"2. 正在生成密码表 '{PASSWORD_TABLE_FILE}'...")
    try:
        with open(PASSWORD_TABLE_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['english_word', 'chinese_char'])
            for eng, chn in zip(english_words, chinese_chars):
                writer.writerow([eng, chn])
        print(f"✓ 成功！密码表已保存到 '{PASSWORD_TABLE_FILE}'。")
        print("!! 重要提示: 请立即将此文件加密压缩，并妥善保管。这是恢复助记词的唯一凭证。")
    except IOError as e:
        print(f"错误: 无法写入文件 '{PASSWORD_TABLE_FILE}'. 错误信息: {e}")


def load_password_table():
    """加载密码表并创建转换字典"""
    if not os.path.exists(PASSWORD_TABLE_FILE):
        print(f"错误: 密码表 '{PASSWORD_TABLE_FILE}' 不存在。请先生成密码表。")
        return None, None

    eng_to_chn = {}
    chn_to_eng = {}
    try:
        with open(PASSWORD_TABLE_FILE, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # 跳过表头
            for row in reader:
                if len(row) == 2:
                    eng, chn = row
                    eng_to_chn[eng] = chn
                    chn_to_eng[chn] = eng
    except (IOError, csv.Error) as e:
        print(f"错误: 读取或解析密码表时出错. 错误信息: {e}")
        return None, None
        
    return eng_to_chn, chn_to_eng

def convert_to_chinese(mnemonic, eng_to_chn):
    """将英文助记词转换为汉字助记词"""
    words = mnemonic.strip().lower().split()
    chinese_mnemonic = []
    for word in words:
        if word in eng_to_chn:
            chinese_mnemonic.append(eng_to_chn[word])
        else:
            print(f"警告: 单词 '{word}' 不在BIP-39词库中，无法转换。")
            return None
    return "".join(chinese_mnemonic)

def convert_to_english(chinese_mnemonic, chn_to_eng):
    """将汉字助记词恢复为英文助记词"""
    chars = list(chinese_mnemonic.strip())
    english_mnemonic = []
    for char in chars:
        if char in chn_to_eng:
            english_mnemonic.append(chn_to_eng[char])
        else:
            print(f"警告: 汉字 '{char}' 不在密码表中，无法恢复。")
            return None
    return " ".join(english_mnemonic)

def main():
    """主菜单函数"""
    while True:
        print("\n" + "="*40)
        print("     助记词保护器")
        print("="*40)
        print("1. 生成新的密码表 (Generate Password Table)")
        print("2. 将英文助记词转换为汉字 (Encrypt Mnemonic)")
        print("3. 将汉字助记词恢复为英文 (Decrypt Mnemonic)")
        print("4. 退出 (Exit)")
        print("-"*40)
        
        choice = input("请输入您的选择 (1-4): ")

        if choice == '1':
            if os.path.exists(PASSWORD_TABLE_FILE):
                confirm = input("警告: 'password_table.csv' 已存在，重新生成将覆盖它，导致旧的汉字助记词无法解密！\n确定要继续吗? (y/n): ").lower()
                if confirm != 'y':
                    continue
            generate_password_table()

        elif choice == '2':
            eng_to_chn, _ = load_password_table()
            if eng_to_chn:
                mnemonic = input("请输入您的12或24个英文助记词 (以空格分隔):\n")
                chinese_result = convert_to_chinese(mnemonic, eng_to_chn)
                if chinese_result:
                    print("\n--- 转换成功 ---")
                    print("您的汉字助记词是:")
                    print(chinese_result)
                    print("!! 重要提示: 请立即手抄下来，并存放在安全的地方。不要截图或以电子方式保存。")

        elif choice == '3':
            _, chn_to_eng = load_password_table()
            if chn_to_eng:
                chinese_mnemonic = input("请输入您手抄的汉字助记词:\n")
                english_result = convert_to_english(chinese_mnemonic, chn_to_eng)
                if english_result:
                    print("\n--- 恢复成功 ---")
                    print("您的原始英文助记词是:")
                    print(english_result)

        elif choice == '4':
            print("程序已退出。")
            break
        else:
            print("输入无效，请输入 1 到 4 之间的数字。")

if __name__ == "__main__":
    main()
