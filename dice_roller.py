import random
import os
import time

def roll_dice():
    # 模拟动画效果
    for _ in range(2):
        print(". ", end="", flush=True)
        time.sleep(0.4)
    
    result = random.randint(1, 6)
    
    print()
    # 简单的字符画增强视觉感
    dice_faces = {
        1:  
            "┌─────────┐\n"+
            "│         │\n"+
            "│    ●   │\n"+
            "│         │\n"+
            "└─────────┘",
        2:  
            "┌─────────┐\n"+
            "│  ●     │\n"+
            "│         │\n"+
            "│      ● │\n"+
            "└─────────┘",
        3: 
            "┌─────────┐\n"+
            "│  ●     │\n"+
            "│    ●   │\n"+
            "│      ● │\n"+
            "└─────────┘",
        4: 
            "┌─────────┐\n"+
            "│  ●  ● │\n"+
            "│         │\n"+
            "│  ●  ● │\n"+
            "└─────────┘",
        5: 
            "┌─────────┐\n"+
            "│  ●  ● │\n"+
            "│    ●   │\n"+
            "│  ●  ● │\n"+
            "└─────────┘",
        6: 
            "┌─────────┐\n"+
            "│  ●  ● │\n"+
            "│  ●  ● │\n"+
            "│  ●  ● │\n"+
            "└─────────┘"
    }
    print(dice_faces[result])

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear') # 清屏，让界面整洁
        
        roll_dice()
        
        cont = input("\n[Enter] 再来")

if __name__ == "__main__":
    main()