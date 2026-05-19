tasks = []

while True:
    print("======================")
    print("      ToDo App       ")
    print("======================")
    print("1. タスク追加")
    print("2. タスク表示")
    print("3. タスク削除")
    print("4. 終了")

    choice = input("選択してください: ")

    if choice == "1":
        task = input("タスク名: ")

        if task.strip() == "":
            print("空のタスクは追加できません")
        else:
            priority = input("優先度（高・中・低）: ")

            if priority not in ["高", "中", "低"]:
                print("優先度は「高・中・低」で入力してください")
            else:
                tasks.append(f"[{priority}] {task}")
                print("タスクを追加しました")

    elif choice == "2":
        if len(tasks) == 0:
            print("タスクはありません")
        else:
            print("\n--- タスク一覧 ---")
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}")

    elif choice == "3":
        if len(tasks) == 0:
            print("削除するタスクがありません")
        else:
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}")

            try:
                delete_num = int(input("削除する番号: "))

                if 1 <= delete_num <= len(tasks):
                    removed = tasks.pop(delete_num - 1)
                    print(f"「{removed}」を削除しました")
                else:
                    print("存在しない番号です")

            except ValueError:
                print("数字を入力してください")

    elif choice == "4":
        print("終了します")
        break

    else:
        print("無効な入力です")