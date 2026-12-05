from collections import defaultdict


MAP = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def sol(path: str) -> int:
    dist = 0
    current = 0

    for waypoint in path:
        next = MAP[waypoint]
        dist += (next - current + 6) % 6 or 6
        current = next

    return dist

def sol2(path: str) -> int:
    raise NotImplementedError

    counts = defaultdict(int)

    for waypoint in path:
        counts[waypoint] += 1

    new_path = ["r"*counts["r"]]
    new_path.extend("")

def sol2(path: str) -> str:
    MAP["r"] = 6
    new_path = sorted(path, key=lambda x: -MAP[x])
    MAP["r"] = 0

    return "".join(new_path)

if __name__ == "__main__":
    assert sol("roygbv") == 11
    assert sol("vbgyor") == 30
    assert sol("vvvvvv") == 35

    assert sol("rvvvbg") == 33

    assert sol2("vrvbvg") == "rvvvbg"


    assert sol(sol2("rvvvbg")) == 33
    assert sol(sol2("groovyyoyo")) == 55
    assert sol(sol2("roygbvroygbvroygbv")) == 103


    with open("input.txt", "r") as fd:

        path = fd.read().strip()

        print("Sol 1: ", sol(path))
        print("Sol 2: ", sol(sol2(path)))
