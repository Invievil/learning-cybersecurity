#!/usr/bin/env python3
import os
import platform
import getpass

print("--- System Information ---")

# Получаем данные
user = getpass.getuser()
arch = platform.architecture()[0]
dist = platform.system()
kernel = platform.release()

# Выводим результат
print(f"Привет, {user}!")
print(f"Система: {dist}")
print(f"Архитектура: {arch}")
print(f"Ядро: {kernel}")
