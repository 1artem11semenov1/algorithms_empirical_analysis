import random
import statistics as st
import time
import csv
import numpy as np
from scipy.stats import beta

import kosaraju

def generate_random_graph(V, E):
    
    # Проверка на максимально возможное количество рёбер
    max_edges = V * (V - 1)
    
    if E > max_edges:
        raise ValueError(f"Слишком много рёбер для {V} вершин. Максимум: {max_edges}")
    
    # Инициализация пустого списка смежности
    adjacency_list = {i: [] for i in range(V)}
    
    edges_added = 0
    
    while edges_added < E:
        # Случайно выбираем две различные вершины
        u = random.randint(0, V - 1)
        v = random.randint(0, V - 1)
        
        # Исключаем петли и дублированные рёбра
        if (u==v) or (v in adjacency_list[u]):
            continue
        
        # Добавляем ребро
        adjacency_list[u].append(v)
        
        edges_added += 1
    
    return adjacency_list

def get_avg_execute_time(graph):
    times = []
    for _ in range(10):
        start = time.perf_counter()
        kosaraju.kosaraju(graph)
        end = time.perf_counter()
        times.append(end - start)
    
    return st.mean(times)


def get_trust_complexity(times, gamma=0.95):
    """
    times: список из 50 замеров для конкретного (V, E)
    gamma: доверительная вероятность
    """
    t_min = min(times)
    t_max = max(times)
    
    # Защита от деления на ноль, если все замеры одинаковы
    if t_max == t_min:
        return t_max 
    
    # 1. Нормировка
    x = [(t - t_min) / (t_max - t_min) for t in times]
    
    # 2. Оценка параметров методом моментов
    mean_x = np.mean(x)
    var_x = np.var(x)
    
    # Защита: для бета-распределения дисперсия должна быть меньше mean*(1-mean)
    if var_x >= mean_x * (1 - mean_x):
        # Если данные слишком шумные, берем упрощенную оценку
        alpha_est, beta_est = 1.0, 1.0 
    else:
        alpha_est = mean_x * ( (mean_x * (1 - mean_x) / var_x) - 1 )
        beta_est = (1 - mean_x) * ( (mean_x * (1 - mean_x) / var_x) - 1 )

    # 3. Нахождение квантиля x_gamma
    # ppf — Percent Point Function (обратная функция распределения)
    x_gamma = beta.ppf(gamma, alpha_est, beta_est)
    
    # 4. Обратное преобразование
    f_gamma = t_min + x_gamma * (t_max - t_min)
    
    return f_gamma


def analyze_algo():
    '''
    рассматриваются точки (V,E)
    V фиксируем (от 50 до 1000 с шагом 50) и варьируем E
    для каждой рассматриваемой точки (V,E) генерируем 50 случайных графов
    и прогоняем 10 раз для получение среднего времени вычисления 

    плотность графа считаем не из соотношения вершин, а по формуле D=E/V(V-1)
    '''

    # Настройки
    densities = {
        'Sparse': [0.005, 0.01, 0.02],
        'Medium': [0.05, 0.1, 0.15],
        'Dense':  [0.3, 0.4, 0.5]
    }
    v_range = range(50, 501, 50)
    filename = "kosaraju_results_500_trustTime.csv"

    # Открываем файл для параллельной записи
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Category', 'Density', 'V', 'E', 'AvgTime'])

        for category, d_values in densities.items():
            print(f'--------------- {category.upper()} ---------------\n')
        
            for D in d_values:
                print(f'Density D={D}:\n')
                times_for_current_D = [] # Массив для вывода в консоль в конце ряда
            
                for V in v_range:
                    E = round(D * V * (V - 1))
                    E = max(0, min(E, V * (V - 1)))
                
                    all_times_for_point = []
                    for _ in range(50):
                        G = generate_random_graph(V, E)
                        all_times_for_point.append(get_avg_execute_time(G))

                    trust_time = get_trust_complexity(all_times_for_point, gamma=0.95)

                    writer.writerow([category, D, V, E, f"{trust_time:.6f}"])
                    file.flush() 
            
                # Вывод массива времени для данной плотности
                print(f"{times_for_current_D}\n")

    print(f"Тестирование завершено. Данные в CSV: {filename}")



    '''
    v_range = range(50, 1001, 50)

    print('--------------- РАЗРЕЖЕННЫЕ ---------------\n')
    print('E=V:\n')
    # разреженый граф
    times_E_eq_V = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, V)
            times_E_eq_V.append(get_avg_execute_time(G))
    print(times_E_eq_V)
    
    print('E=2V:\n')
    times_E_2V = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, 2*V)
            times_E_2V.append(get_avg_execute_time(G))
    print(times_E_2V)

    print('E=5V:\n')
    times_E_5V = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, 5*V)
            times_E_5V.append(get_avg_execute_time(G))
    print(times_E_5V)
    
    print('полный массив с разреженными:\n')
    times_sparse_graphs = times_E_eq_V + times_E_2V + times_E_5V


    print('--------------- Средняя плотность ---------------\n')
    print('E=VlnV:\n')
    # разреженый граф
    times_E_VlogV = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(V*math.log(V)))
            times_E_VlogV.append(get_avg_execute_time(G))
    print(times_E_VlogV)
    
    print('E=V^1.4:\n')
    times_E_Vp14 = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(math.pow(V,1.4)))
            times_E_Vp14.append(get_avg_execute_time(G))
    print(times_E_Vp14)

    print('E=VsqrtV:\n')
    times_E_VsqrtV = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(V*math.sqrt(V)))
            times_E_VsqrtV.append(get_avg_execute_time(G))
    print(times_E_VsqrtV)
    
    print('полный массив с графами средней плотности:\n')
    times_med_graphs = times_E_VlogV + times_E_Vp14 + times_E_VsqrtV

    print('--------------- Высокая плотность ---------------\n')
    print('E=0,1V^2:\n')
    # разреженый граф
    times_E_01V2 = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(0,1*math.pow(V,2)))
            times_E_01V2.append(get_avg_execute_time(G))
    print(times_E_01V2)
    
    print('E=0,2V^2:\n')
    # разреженый граф
    times_E_02V2 = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(0,2*math.pow(V,2)))
            times_E_02V2.append(get_avg_execute_time(G))
    print(times_E_02V2)

    print('E=0,4V^2:\n')
    # разреженый граф
    times_E_04V2 = []
    for V in v_range:
        for _ in range(50):
            G = generate_random_graph(V, round(0,4*math.pow(V,2)))
            times_E_04V2.append(get_avg_execute_time(G))
    print(times_E_04V2)
    
    print('полный массив с графами высокой плотности:\n')
    times_hard_graphs = times_E_01V2 + times_E_02V2 + times_E_04V2
    '''

    '''
    plt.figure()
    plt.plot(v_range, times_good_case, 'D-', linewidth=2, markersize=6, label = 'разреженый граф')
    plt.xlabel('Количество вершин', fontsize=12)
    plt.ylabel('Время выполнения', fontsize=12)
    plt.grid(True)
    plt.show()
    '''
    '''
    # полный граф
    times_bad_case = []
    for V in v_range:
        G = generate_random_graph(V, V*(V-1))
        times_bad_case.append(get_avg_execute_time(G))
    '''
    '''
    plt.figure()
    plt.xlabel('Количество вершин', fontsize=12)
    plt.ylabel('Время выполнения', fontsize=12)
    plt.grid(True)
    plt.show()
    '''

    '''
    # гистограмма разреженый граф
    graph1 = generate_random_graph(200,200)
    times = []
    for _ in range(1000):
        times.append(get_avg_execute_time(graph1))
    
    plt.figure()    
    plt.hist(times, bins=200, density=True, alpha=0.7, color='skyblue', edgecolor='black')
    plt.show()
    
    # гистограмма полный граф
    graph1 = generate_random_graph(50,50*49)
    times = []
    for _ in range(5000):
        times.append(get_avg_execute_time(graph1))
    
    plt.figure()    
    plt.hist(times, bins=200, density=True, alpha=0.7, color='lightcoral', edgecolor='darkred')
    plt.show()
    '''
    #return [times_good_case, times_bad_case]

if __name__ == "__main__":
    print(analyze_algo())
