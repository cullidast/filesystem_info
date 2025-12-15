import matplotlib.pyplot as plt
import numpy as np

# ==============================
# Настройка: укажите нужные входные комбинации
# ==============================
# Вариант 1: все 16 комбинаций (как в вашем примере)
input_combinations = list(range(16))

# Вариант 2 (раскомментируйте, чтобы использовать свою последовательность):
# input_combinations = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Вариант 3 (пример: только ключевые случаи):
input_combinations = [0, 1, 2, 4, 8, 3, 5, 6, 7, 15]

# ==============================
# Генерация сигналов
# ==============================
D = np.array([[int(b) for b in format(i, '04b')] for i in input_combinations])
D3, D2, D1, D0 = D[:,0], D[:,1], D[:,2], D[:,3]

# Логика приоритетного шифратора
A1 = D3 | D2
A0 = D3 | ((~D2.astype(bool)) & D1.astype(bool)).astype(int)
V  = D3 | D2 | D1 | D0

# Временная ось
t = np.arange(len(input_combinations))

# ==============================
# Построение графика
# ==============================
plt.figure(figsize=(14, 7))

plt.step(t, D3 + 6, where='post', linewidth=2, label='D3')
plt.step(t, D2 + 5, where='post', linewidth=2, label='D2')
plt.step(t, D1 + 4, where='post', linewidth=2, label='D1')
plt.step(t, D0 + 3, where='post', linewidth=2, label='D0')
plt.step(t, A1 + 2, where='post', linewidth=2, label='A1')
plt.step(t, A0 + 1, where='post', linewidth=2, label='A0')
plt.step(t, V,     where='post', linewidth=2, label='V')

# Подписи по оси X: бинарные комбинации
x_labels = [format(i, '04b') for i in input_combinations]
plt.xticks(t, x_labels, rotation=45, ha='right')

# Оформление
plt.yticks(range(8), ['V', 'A0', 'A1', 'D0', 'D1', 'D2', 'D3', ''])
plt.grid(True, alpha=0.3)
plt.title('Временные диаграммы работы приоритетного шифратора', fontsize=14)
plt.xlabel('Входная комбинация D3D2D1D0', fontsize=12)
plt.ylabel('Уровень сигнала', fontsize=12)
plt.legend(loc='upper right')
plt.tight_layout()

# Показать график
plt.show()