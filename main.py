from solver import HitAndBlowSolver


def main():

    solver = HitAndBlowSolver(digits=4)

    print("=" * 50)
    print("       HIT AND BLOW SOLVER")
    print("       Minimax Algorithm")
    print("=" * 50)

    print("ルール：4桁・重複なし・先頭0あり")
    print("入力例：1 2（1 Hit, 2 Blow）")
    print("undo：直前の入力を取り消す")
    print("reset：最初からやり直す")
    print("quit：終了する")

    while True:

        turn = len(solver.history) + 1

        print("\n" + "-" * 50)
        print(f"第{turn}回")
        print(f"残り候補数：{solver.remaining_count:,}")

        if solver.remaining_count <= 10:
            print(
                "正解候補：",
                ", ".join(solver.candidates)
            )

        print("次の数字を計算しています...")

        guess = solver.suggest()

        print(f"\n推奨する数字：{guess}")

        while True:

            user_input = input(
                "Hit数とBlow数を入力 > "
            ).strip().lower()

            if user_input == "quit":
                print("終了します。")
                return

            if user_input == "reset":
                solver.reset()
                print("ゲームを初期化しました。")
                break

            if user_input == "undo":

                if solver.undo():
                    print("直前の入力を取り消しました。")
                    break

                print("取り消せる入力がありません。")
                continue

            try:

                hit, blow = map(int, user_input.split())

                solver.update(guess, hit, blow)

            except ValueError as error:

                print(f"入力エラー：{error}")
                continue

            if hit == solver.digits:

                print("\n" + "=" * 50)
                print(f"正解：{guess}")
                print(f"回答回数：{turn}回")
                print("=" * 50)

                return

            break


if __name__ == "__main__":
    main()