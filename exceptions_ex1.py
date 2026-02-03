"""Extracted from: תרגילים Exceptions - חלק א.pdf

This file contains the original function skeletons from the worksheet.
"""

def calc_ratio(a, b):
    try:
        a = int(a)
        b = int(b)
        return a / b
    except ValueError:
        return "error"


def get_total(stats, key, bonus):
    try:
        return stats[key] + int(bonus)
    except TypeError,ValueError:
        return -1


def pick_and_divide(items, index, div):
    try:
        value = items[index]
        return value / div
    except TypeError,ZeroDivisionError,IndexError:
        return None


def parse_pair(expr):
    try:
        left, right = expr.split(":")
        return int(left) + int(right)
    except ValueError:
        return "bad"


def middle_digit(text):
    try:
        n = int(text)
        s = str(n)
        return int(s[len(s) // 2])
    except ValueError,TypeError:
        return -999


def get_city(profile):
    try:
        return profile["address"]["city"].upper()
    except TypeError,KeyError:
        return "unknown"


def normalize_name(name):
    try:
        cleaned = name.strip()
        return cleaned.lower()
    except TypeError:
        return "invalid"


def parse_binary(bits):
    try:
        return int(bits, 2)
    except TypeError:
        return 0


def sum_csv_numbers(csv_text):
    try:
        parts = csv_text.split(",")
        nums = list(map(int, parts))
        return sum(nums)
    except ValueError, TypeError:
        return "fail"


def power_from_dict(data):
    try:
        base = data["base"]
        exp = data["exp"]
        return base ** exp
    except KeyError,TypeError:
        return None
