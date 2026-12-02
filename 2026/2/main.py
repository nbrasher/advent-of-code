from collections import Counter

from common import run


def day_2(inp: str) -> int:
    data = inp.splitlines()
    print(f"{len(data)} lines in data")

    pattern = "roygbv"
    pos = {c: i for i, c in enumerate(pattern)}
    moves = Counter(data[0])

    cur = "r"
    ret = 0
    while moves.keys():
        cur_pos = pos[cur]

        for i in range(6):
            cand_move = pattern[(cur_pos - i) % 6]
            if cand_move in moves:
                moves[cand_move] -= 1
                if moves[cand_move] == 0:
                    moves.pop(cand_move)

                ret += 6 - i
                cur = cand_move

                break

    return ret


if __name__ == "__main__":
    run(day_2)