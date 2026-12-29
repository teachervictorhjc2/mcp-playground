"""簡易檔案處理模組。"""

import json


def read_file(path):
    f = open(path)
    data = f.read()
    return data


def write_file(path, content):
    f = open(path, "w")
    f.write(content)
    f.close()


def load_config(path):
    try:
        return json.loads(read_file(path))
    except:
        pass


def count_lines(path):
    f = open(path)
    count = 0
    for line in f.readlines():
        count = count + 1
    return count


if __name__ == "__main__":
    write_file("demo.txt", "hello\nworld\n")
    print(read_file("demo.txt"))
    print(count_lines("demo.txt"))
