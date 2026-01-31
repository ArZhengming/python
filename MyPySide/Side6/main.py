def calculate_sum(a, b):
    return a + b

def greet(name):
    return f"Hello, {name}!"

def sort_numbers(numbers):
    """
    对数字列表进行排序
    参数：numbers - 需要排序的数字列表
    返回：排序后的列表
    """
    return sorted(numbers)

if __name__ == "__main__":
    print(calculate_sum(1, 2))
    print(greet("World"))
    # 测试排序函数
    test_numbers = [64, 34, 25, 12, 22, 11, 90]
    sorted_numbers = sort_numbers(test_numbers)
    print(f"排序前: {test_numbers}")
    print(f"排序后: {sorted_numbers}")