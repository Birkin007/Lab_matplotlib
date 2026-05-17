#!/usr/bin/env python3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
from matplotlib.animation import FuncAnimation, PillowWriter

os.makedirs('results/episode2', exist_ok=True)


filename = 'data/2.dat'

with open(filename, 'r') as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]
print(f"Прочитано строк: {len(lines)}")
if len(lines) % 2 != 0:
    print("Ошибка: нечётное количество строк в файле!")
    exit(1)
num_frames = len(lines) // 2
print(f"Найдено кадров: {num_frames}")
frames = []
for i in range(num_frames):
    x_vals = list(map(float, lines[2*i].split()))
    y_vals = list(map(float, lines[2*i+1].split()))
    frames.append((x_vals, y_vals))
    print(f"Кадр {i+1}: {len(x_vals)} точек")
all_x = []
all_y = []
for x_vals, y_vals in frames:
    all_x.extend(x_vals)
    all_y.extend(y_vals)

x_min, x_max = min(all_x), max(all_x)
y_min, y_max = min(all_y), max(all_y)

x_margin = (x_max - x_min) * 0.1
y_margin = (y_max - y_min) * 0.1

x_lim = (x_min - x_margin, x_max + x_margin)
y_lim = (y_min - y_margin, y_max + y_margin)

print(f"Границы: X = [{x_lim[0]:.2f}, {x_lim[1]:.2f}], Y = [{y_lim[0]:.2f}, {y_lim[1]:.2f}]")

fig, ax = plt.subplots(figsize=(12, 7))
line, = ax.plot([], [], 'b-o', linewidth=2, markersize=4)
ax.set_xlim(x_lim)
ax.set_ylim(y_lim)
ax.grid(True, linestyle=':', linewidth=0.5, color='gray', alpha=0.7)
ax.set_xlabel('X координата', fontsize=12)
ax.set_ylabel('Y координата', fontsize=12)
ax.set_title('Эволюция процесса', fontsize=14, fontweight='bold')

frame_text = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=12,
                     bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

def init():
    line.set_data([], [])
    frame_text.set_text('')
    return line, frame_text

def update(frame_idx):
    x_vals, y_vals = frames[frame_idx]
    line.set_data(x_vals, y_vals)
    frame_text.set_text(f'Кадр {frame_idx + 1} / {num_frames}')
    ax.set_title(f'Эволюция процесса — Кадр {frame_idx + 1} из {num_frames}')
    return line, frame_text

anim = FuncAnimation(fig, update, frames=num_frames, init_func=init, blit=True, repeat=True, interval=500)

output_gif = 'results/episode2/animation.gif'
anim.save(output_gif, writer=PillowWriter(fps=4))
plt.close()

print(f"\nГотово! GIF сохранён: {output_gif}")

print("\nСохраняем отдельные кадры...")
for idx, (x_vals, y_vals) in enumerate(frames):
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(x_vals, y_vals, 'b-o', linewidth=2, markersize=4)
    ax.set_xlim(x_lim)
    ax.set_ylim(y_lim)
    ax.grid(True, linestyle=':', linewidth=0.5, color='gray')
    ax.set_xlabel('X координата')
    ax.set_ylabel('Y координата')
    ax.set_title(f'Кадр {idx+1} из {num_frames}')
    plt.savefig(f'results/episode2/frame_{idx+1:03d}.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  frame_{idx+1:03d}.png")

print("\nВСЁ ГОТОВО! Результаты в папке results/episode2/")
