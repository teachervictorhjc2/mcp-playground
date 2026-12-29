"""簡易檔案處理模組。"""

import json


def read_file(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def load_config(path):
    try:
        return json.loads(read_file(path))
    except:
        pass


def count_lines(path):
    count = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            count = count + 1
    return count


if __name__ == "__main__":
    write_file("demo.txt", "hello\nworld\n")
    print(read_file("demo.txt"))
    print(count_lines("demo.txt"))
