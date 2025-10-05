def add_from_str(s: str) -> int:
    num1, num2 = map(int, s.split())
    return num1 + num2


if __name__ == "__main__":
    line = input()
    result = add_from_str(line)
    print(result)
