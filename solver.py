from itertools import permutations
from collections import Counter


class HitAndBlowSolver:
    """ミニマックス法を用いたHit and Blowソルバー。"""

    def __init__(self, digits=4):
        self.digits = digits

        # 提示可能な全数字を生成
        self.all_numbers = [
            "".join(p)
            for p in permutations("0123456789", digits)
        ]

        # 数字ごとのビットマスクを事前計算
        self.masks = {
            number: self.create_mask(number)
            for number in self.all_numbers
        }

        self.reset()

    def reset(self):
        """ゲームの状態を初期化する。"""
        self.candidates = self.all_numbers.copy()
        self.history = []

    @staticmethod
    def create_mask(number):
        """数字の集合をビットマスクに変換する。"""
        mask = 0

        for digit in number:
            mask |= 1 << int(digit)

        return mask

    def evaluate(self, guess, answer):
        """Hit数とBlow数を計算する。"""

        hit = sum(
            g == a
            for g, a in zip(guess, answer)
        )

        common = (
            self.masks[guess] & self.masks[answer]
        ).bit_count()

        blow = common - hit

        return hit, blow

    def update(self, guess, hit, blow):
        """入力された結果に基づいて正解候補を絞り込む。"""

        if guess not in self.masks:
            raise ValueError("無効な数字です。")

        if hit < 0 or blow < 0:
            raise ValueError("負の値は入力できません。")

        if hit + blow > self.digits:
            raise ValueError("HitとBlowの合計が桁数を超えています。")

        new_candidates = [
            candidate
            for candidate in self.candidates
            if self.evaluate(guess, candidate) == (hit, blow)
        ]

        if not new_candidates:
            raise ValueError(
                "正解候補が存在しません。"
                "入力されたHit・Blowを確認してください。"
            )

        self.candidates = new_candidates
        self.history.append((guess, hit, blow))

    def suggest(self):
        """ミニマックス法で次の数字を提案する。"""

        # 初回は数字の対称性から任意の数字でよい
        if not self.history:
            return "1234567890"[:self.digits]

        # 正解候補が1件の場合
        if len(self.candidates) == 1:
            return self.candidates[0]

        candidate_set = set(self.candidates)

        # 正解候補を先に評価する
        search_space = self.candidates + [
            number
            for number in self.all_numbers
            if number not in candidate_set
        ]

        best_guess = None
        best_score = (
            float("inf"),
            float("inf"),
            float("inf")
        )

        for guess in search_space:

            groups = Counter()
            abandoned = False

            for answer in self.candidates:

                result = self.evaluate(guess, answer)
                groups[result] += 1

                # 現在の最良値を超えた場合は探索を打ち切る
                if groups[result] > best_score[0]:
                    abandoned = True
                    break

            if abandoned:
                continue

            # 最悪の場合に残る候補数
            worst_case = max(groups.values())

            # 期待残存候補数に比例する値
            expected_remaining = sum(
                count ** 2
                for count in groups.values()
            )

            # 正解候補に含まれる数字を優先
            candidate_penalty = (
                0 if guess in candidate_set else 1
            )

            score = (
                worst_case,
                expected_remaining,
                candidate_penalty
            )

            if score < best_score:
                best_score = score
                best_guess = guess

        return best_guess

    def undo(self):
        """直前の入力を取り消す。"""

        if not self.history:
            return False

        previous_history = self.history[:-1]

        self.reset()

        for guess, hit, blow in previous_history:
            self.update(guess, hit, blow)

        return True

    @property
    def remaining_count(self):
        """残っている正解候補数を返す。"""
        return len(self.candidates)