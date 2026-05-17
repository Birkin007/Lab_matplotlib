#!/usr/bin/env python3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
import glob

os.makedirs('results/episode1', exist_ok=True)
dat_files = glob.glob('data/00*.dat')
dat_files.sort()

print(f"Найдено файлов для Эпизода 1: {len(dat_files)}")
for f in dat_files:
    print(f"  {os.path.basename(f)}")

if not dat_files:
    print("Ошибка: не найдено файлов 001.dat-005.dat в папке data/")
    exit(1)

def read_points(filename):
    """Читает точки из файла: первая строка N, затем N строк X Y"""
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    if not lines:
        return [], []

    try:
        N = int(lines[0])
    except ValueError:
        print(f"  Ошибка: первая строка не число в {filename}")
        return [], []

    x_coords = []
    y_coords = []

    for i in range(1, min(N, len(lines)-1) + 1):
        parts = lines[i].split()
        if len(parts) >= 2:
            try:
                x = float(parts[0])
                y = float(parts[1])
                x_coords.append(x)
                y_coords.append(y)
            except ValueError:
                continue

    return x_coords, y_coords

for dat_file in dat_files:
    print(f"\nОбработка: {os.path.basename(dat_file)}")

    x_coords, y_coords = read_points(dat_file)

    if len(x_coords) == 0:
        print(f"  Пропускаем (нет точек)")
        continue

    print(f"  Точек: {len(x_coords)}")
    print(f"  X: от {min(x_coords):.1f} до {max(x_coords):.1f}")
    print(f"  Y: от {min(y_coords):.1f} до {max(y_coords):.1f}")

    # Создаём график
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.scatter(x_coords, y_coords, s=80, c='red', alpha=0.7, 
               edgecolors='black', linewidth=1.5)

    # Делаем оси пропорциональными
    ax.set_aspect('equal')

    # Добавляем сетку
    ax.grid(True, linestyle='--', alpha=0.6)


    base_name = os.path.basename(dat_file)
    ax.set_title(f'Точки из файла {base_name} (N={len(x_coords)})', fontsize=14, fontweight='bold')
    ax.set_xlabel('Координата X', fontsize=12)
    ax.set_ylabel('Координата Y', fontsize=12)

    #отступы
    if len(x_coords) > 1:
        margin_x = (max(x_coords) - min(x_coords)) * 0.05
        margin_y = (max(y_coords) - min(y_coords)) * 0.05
    else:
        margin_x = 1
        margin_y = 1

    ax.set_xlim(min(x_coords) - margin_x, max(x_coords) + margin_x)
    ax.set_ylim(min(y_coords) - margin_y, max(y_coords) + margin_y)


    output_name = base_name.replace('.dat', '.png')
    output_path = f'results/episode1/{output_name}'
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()

    print(f"  Сохранён: {output_path}")

print("\n" + "="*50)
print("ГОТОВО! Все графики для Эпизода 1 в папке results/episode1/")
print("="*50)

print("\nСохранённые файлы:")
saved = sorted(glob.glob('results/episode1/*.png'))
for f in saved:
    print(f"  {os.path.basename(f)}")
