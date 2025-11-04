#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

def strip_inline_comment(s: str) -> str:
    """
    Видаляє inline-коментар, який починається з ';' або '#', але поважає лапки (" або ').
    Повертає рядок без коментару (зріже пробіли в кінці).
    """
    in_single = False
    in_double = False
    result_chars = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "'" and not in_double:
            in_single = not in_single
            result_chars.append(ch)
        elif ch == '"' and not in_single:
            in_double = not in_double
            result_chars.append(ch)
        elif not in_single and not in_double and (ch == ';' or ch == '#'):
            # починається коментар — припиняємо збирати
            break
        else:
            result_chars.append(ch)
        i += 1
    return ''.join(result_chars).rstrip()

def parse_ini(filename):
    ini_data = {}
    current_section = None

    if not os.path.exists(filename):
        raise FileNotFoundError(f"Файл не знайдено: {filename}")

    with open(filename, 'r', encoding='utf-8') as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            # Якщо рядок починається з # або ; — повністю пропускаємо
            if line.startswith('#') or line.startswith(';'):
                continue

            # Якщо секція
            if line.startswith('[') and line.endswith(']'):
                current_section = line[1:-1].strip()
                ini_data[current_section] = {}
                continue

            # Якщо ключ = значення
            if '=' in line and current_section is not None:
                # Відділяємо ліву і праву частини (только первый '=')
                key_part, value_part = line.split('=', 1)
                key = key_part.strip()
                # Видаляємо inline-коментар з правої частини (value)
                value_clean = strip_inline_comment(value_part).strip()
                # Знімаємо лапки якщо вони навколо значення
                if (value_clean.startswith('"') and value_clean.endswith('"')) or \
                   (value_clean.startswith("'") and value_clean.endswith("'")):
                    value_clean = value_clean[1:-1]
                ini_data[current_section][key] = value_clean
            else:
                # Рядок не розпізнано — ігноруємо
                # (можеш розкоментувати для дебагу)
                # print(f"Пропущено рядок: {line}")
                continue

    return ini_data

if __name__ == "__main__":
    # Вкажи тут повний шлях до config.ini в папці pyton на робочому столі
    ini_file = '/Users/timuryamchuk/Desktop/pyton/config.ini'

    data = parse_ini(ini_file)
    for section, values in data.items():
        print(f"[{section}]")
        for key, value in values.items():
            print(f"{key} = {value}")
