tasks = []

while True:
    print("======================")
    print("      ToDo App       ")
    print("======================")
    print("1. タスク追加")
    print("2. タスク表示")
    print("3. タスク削除")
    print("4. タスク削除")
    print("5. 終了")

    choice = input("選択してください: ")

    if choice == "1":
        task = input("タスク名: ")
        tasks.append(task)
        print("タスクを追加しました")

    elif choice == "2":
        print("\n--- タスク一覧 ---")
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")

    elif choice == "3":
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")

        delete_num = int(input("削除する番号: "))

        if 1 <= delete_num <= len(tasks):
            removed = tasks.pop(delete_num - 1)
            
    elif choice == "4":
        task = input("タスク名: ")

        if task.strip() == "":
            print("空のタスクは追加できません")
        else:
        tasks.append(task)
            print("タスクを追加しました")

    elif choice == "5":
        print("終了します")
        break

    else:
        print("無効な入力です")