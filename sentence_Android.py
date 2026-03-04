import random
import os
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def select_file():
    files = [f for f in os.listdir('.') if f.endswith('.txt')]
    
    if not files:
        print("\n当前文件夹下没有找到任何 .txt 文件...")
        return None

    while True:
        clear_screen()
        print("\n--- 选择要读取的文件 ---\n")
        for index, file in enumerate(files):
            print(f"[{index + 1}] {file}")
        
        print("\n", "-" * 35)
        choice = input("输入文件编号，或输入 [q] 退出: ").strip().lower()
        if choice.lower() == 'q':
            print("程序已退出...")
            return None
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(files):
                return files[idx]
        input("选择无效，按 [Enter] 重试...")

def start_file_viewer():
    # 1. 让用户选文件
    filename = select_file()
    if filename is None:
        return

    # 2. 读取选中的文件
    try:
        # 获取初始句子列表并打乱
        with open(filename, "r", encoding="utf-8") as f:
            pool = [line.strip() for line in f if line.strip()]
            r_pool = []
            random.shuffle(pool)
    except Exception as e:
        print(f"读取文件失败: {e}")
        return

    if not pool:
        print(f"文件 '{filename}' 无内容。")
        input("按 [Enter] 返回...")
        start_file_viewer()
        return

    clear_screen()

    # 3. 逻辑处理
    index = 0
    length = len(pool)
    while len(pool) > 0:
        sentence = pool.pop()
        index += 1

        print(f"\n--- 进度: [{index}/{length}] ---")
        print(f"{sentence}\n")
        
        if len(r_pool) > 0:
            print("--- 没背过的 ---")
            for s in r_pool:
                print(s)
            print("\n")
        print("-" * 35)
        
        while True:
            user_input = input("[Enter] 进入下一个 | 输入 [r] : 没背过 | 输入 [q] : 退出文件\n").strip().lower()

            if user_input == 'q':
                print(f"\n已退出文件：{filename}")
                input("\n按 [Enter] 返回文件选择...")
                start_file_viewer()
                return
            elif user_input == 'r':
                # 记录没背过的句子
                if sentence not in r_pool:
                    r_pool.append(sentence)
                break
            elif user_input == '':
                break
            else:
                print("\n【无效输入】：请重新确认...")
            
        clear_screen()
    
    print("\n全部完成！\n")
    print("-"*35)
    print("-"*35)
    if len(r_pool) > 0:
        for s in r_pool:
            print(s)

    input("\n按 [Enter] 返回文件选择...")
    start_file_viewer()

if __name__ == "__main__":
    try:
        script_path = os.path.dirname(os.path.abspath(sys.argv[0]))
        os.chdir(script_path)
    except Exception as e:
        print(f"路径切换失败：{e}")
    start_file_viewer()