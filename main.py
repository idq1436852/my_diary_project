import datetime

def write_diary():
    # 1. 获取系统时间
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M:%S")

    # 2. 让用户输入日记内容
    print("📝 写下你今天的日记吧！（输入完成后按 Enter）")
    content = input("👉 ")

    # 3. 组合内容并保存到文件
    with open("diary.txt", "a", encoding="utf-8") as f:
        f.write(f"[{date_str}]\n{content}\n\n")

    print("✅ 日记已保存！")

def read_diary():
    print("\n📖 你的全部日记内容如下：\n")
    try:
        with open("diary.txt", "r", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("还没有写过日记哦～")

if __name__ == "__main__":
    print("🌱 欢迎使用日记记录器")
    print("1️⃣ 写日记")
    print("2️⃣ 查看日记")
    choice = input("请输入选项：")

    if choice == "1":
        write_diary()
    elif choice == "2":
        read_diary()
    else:
        print("❌ 无效选项")