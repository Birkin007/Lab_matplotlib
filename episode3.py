#!/usr/bin/env python3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
from collections import defaultdict

os.makedirs('results/episode3', exist_ok=True)

filename = 'data/students.csv'

teachers = []
groups = []
grades = []

with open(filename, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line:
            parts = line.split(';')
            if len(parts) == 3:
                teacher, group, grade = parts
                teachers.append(teacher)
                groups.append(group)
                grades.append(int(grade))

print(f"Загружено записей: {len(grades)}")
print(f"Уникальных преподавателей: {set(teachers)}")
print(f"Уникальных групп: {set(groups)}")
print(f"Диапазон оценок: от {min(grades)} до {max(grades)}")

teacher_avg = {}
teacher_all_grades = defaultdict(list)

for t, g in zip(teachers, grades):
    teacher_all_grades[t].append(g)

for t, grade_list in teacher_all_grades.items():
    teacher_avg[t] = np.mean(grade_list)

sorted_teachers = sorted(teacher_avg.keys(), key=lambda x: teacher_avg[x], reverse=True)
sorted_avg = [teacher_avg[t] for t in sorted_teachers]

fig1, ax1 = plt.subplots(figsize=(10, 6))
bars = ax1.barh(sorted_teachers, sorted_avg, color='skyblue', edgecolor='black')
ax1.set_xlabel('Средний балл', fontsize=12)
ax1.set_ylabel('Преподаватель', fontsize=12)
ax1.set_title('Средний балл по преподавателям', fontsize=14, fontweight='bold')
ax1.grid(axis='x', linestyle='--', alpha=0.7)

for bar, avg in zip(bars, sorted_avg):
    ax1.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2, 
             f'{avg:.2f}', va='center', fontsize=10)

plt.tight_layout()
plt.savefig('results/episode3/teachers_avg.png', dpi=150)
plt.close()
print("Сохранён: results/episode3/teachers_avg.png")

group_grade_counts = defaultdict(lambda: defaultdict(int))
all_groups = set()

for gr, grade in zip(groups, grades):
    group_grade_counts[gr][grade] += 1
    all_groups.add(gr)

sorted_groups = sorted(all_groups)
grade_values = sorted(set(grades))  # все оценки, которые есть в данных

fig2, ax2 = plt.subplots(figsize=(12, 6))
bottom = np.zeros(len(sorted_groups))

colors = plt.cm.viridis(np.linspace(0.2, 0.9, len(grade_values)))

for i, grade in enumerate(grade_values):
    counts = [group_grade_counts[gr][grade] for gr in sorted_groups]
    bars = ax2.bar(sorted_groups, counts, bottom=bottom, label=f'Оценка {grade}', color=colors[i])
    bottom += np.array(counts)

ax2.set_xlabel('Группа', fontsize=12)
ax2.set_ylabel('Количество студентов', fontsize=12)
ax2.set_title('Распределение оценок по группам (stacked bar chart)', fontsize=14, fontweight='bold')
ax2.legend(loc='upper right')
ax2.grid(axis='y', linestyle='--', alpha=0.3)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('results/episode3/groups_stacked.png', dpi=150)
plt.close()
print("Сохранён: results/episode3/groups_stacked.png")

teacher_grade_counts = defaultdict(lambda: defaultdict(int))
for t, grade in zip(teachers, grades):
    teacher_grade_counts[t][grade] += 1

all_grades = sorted(set(grades))
sorted_teachers_list = sorted(teacher_avg.keys(), key=lambda x: teacher_avg[x], reverse=True)

x = np.arange(len(sorted_teachers_list))
width = 0.8 / len(all_grades)  # ширина для каждой оценки

fig3, ax3 = plt.subplots(figsize=(12, 6))

for i, grade in enumerate(all_grades):
    counts = [teacher_grade_counts[t][grade] for t in sorted_teachers_list]
    offset = (i - len(all_grades)/2) * width + width/2
    ax3.bar(x + offset, counts, width, label=f'Оценка {grade}')

ax3.set_xlabel('Преподаватель', fontsize=12)
ax3.set_ylabel('Количество студентов', fontsize=12)
ax3.set_title('Распределение оценок по преподавателям (grouped bar chart)', fontsize=14, fontweight='bold')
ax3.set_xticks(x)
ax3.set_xticklabels(sorted_teachers_list, rotation=45, ha='right')
ax3.legend(loc='upper right')
ax3.grid(axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig('results/episode3/teachers_grouped.png', dpi=150)
plt.close()
print("Сохранён: results/episode3/teachers_grouped.png")

print("\n" + "="*50)
print("АНАЛИТИКА")
print("="*50)

#халява
best_teacher = max(teacher_avg.keys(), key=lambda x: teacher_avg[x])
print(f"\n🏆 САМЫЙ ХАЛЯВНЫЙ ПРЕПОД: {best_teacher}")
print(f"    Средний балл: {teacher_avg[best_teacher]:.2f}")

#нехалява
worst_teacher = min(teacher_avg.keys(), key=lambda x: teacher_avg[x])
print(f"\n📉 САМЫЙ НЕХАЛЯВНЫЙ ПРЕПОД: {worst_teacher}")
print(f"    Средний балл: {teacher_avg[worst_teacher]:.2f}")

#группа_дебилов
group_avg = {}
for gr in all_groups:
    group_grades = [grades[i] for i in range(len(groups)) if groups[i] == gr]
    group_avg[gr] = np.mean(group_grades)

worst_group = min(group_avg.keys(), key=lambda x: group_avg[x])
print(f"\n🎓 САМАЯ РАЗДОЛБАЙСКАЯ ГРУППА: {worst_group}")
print(f"    Средний балл: {group_avg[worst_group]:.2f}")

#cтатистика
print("\n📊 ОБЩАЯ СТАТИСТИКА:")
print(f"    Всего студентов (с учётом повторных сдач): {len(grades)}")
print(f"    Средний балл по всем: {np.mean(grades):.2f}")
print(f"    Медиана: {np.median(grades):.2f}")
print(f"    Стандартное отклонение: {np.std(grades):.2f}")

print("\n📈 РАСПРЕДЕЛЕНИЕ ОЦЕНОК:")
for grade in sorted(set(grades)):
    count = grades.count(grade)
    percent = count / len(grades) * 100
    print(f"    Оценка {grade:2d}: {count:3d} студент(ов) ({percent:5.1f}%)")

print("\n✅ Все графики сохранены в папке results/episode3/")
