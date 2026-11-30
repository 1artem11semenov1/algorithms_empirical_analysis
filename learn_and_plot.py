import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

def run():
    # 1. Загрузка данных
    df = pd.read_csv("kosaraju_results_500_trustTime.csv")
    categories = ['Sparse', 'Medium', 'Dense']

    fig, axes = plt.subplots(1, 3, figsize=(24, 8))
    sns.set_theme(style="whitegrid")

    for i, cat in enumerate(categories):
        data_cat = df[df['Category'] == cat].copy()
        data_cat = data_cat.sort_values(['Density', 'V'])
    
        y = data_cat['AvgTime']
        X_full = data_cat[['V', 'E']]
        X_e = data_cat[['E']]
    
        # --- КОРРЕЛЯЦИЯ ---
        corr_ve = data_cat['V'].corr(data_cat['E'])
    
        # --- ОБУЧЕНИЕ МОДЕЛЕЙ ---
        model_full = LinearRegression().fit(X_full, y)
        model_e = LinearRegression().fit(X_e, y)
    
        data_cat['Reg_Full'] = model_full.predict(X_full)
        data_cat['Reg_E'] = model_e.predict(X_e)
    
        # Теория для масштаба
        last_row = data_cat.iloc[-1]
        k_theory = last_row['AvgTime'] / (last_row['V'] + last_row['E'])
        data_cat['Theory'] = k_theory * (data_cat['V'] + data_cat['E'])
    
        # --- ВИЗУАЛИЗАЦИЯ ---
        ax = axes[i]
        sns.scatterplot(data=data_cat, x="V", y="AvgTime", hue="Density", ax=ax, s=80, alpha=0.6)
    
        densities = sorted(data_cat['Density'].unique())
        colors = sns.color_palette("viridis", n_colors=len(densities))
    
        for idx, d in enumerate(densities):
            sub = data_cat[data_cat['Density'] == d]
            # Сплошная линия - полная регрессия f(V, E)
            ax.plot(sub['V'], sub['Reg_Full'], color=colors[idx], linestyle='-', linewidth=2.5, 
                label=f'f(V,E) D={d}')
            # Тонкий пунктир - регрессия f(E)
            ax.plot(sub['V'], sub['Reg_E'], color=colors[idx], linestyle=':', linewidth=1.5, 
                alpha=0.8, label=f'f(E) D={d}')
    
        # Теория красным
        theory_sub = data_cat[data_cat['Density'] == densities[-1]]
        ax.plot(theory_sub['V'], theory_sub['Theory'], 'r--', linewidth=2, label='Theory O(V+E)')

        # Оформление заголовка с корреляцией
        ax.set_title(f'КАТЕГОРИЯ: {cat.upper()}\nCorr(V, E) = {corr_ve:.4f}')
        ax.legend(fontsize='xx-small', ncol=2, loc='upper left')

        # --- ВЫВОД В КОНСОЛЬ ---
        a, b = model_full.coef_
        c = model_full.intercept_
    
        # Извлекаем коэффициент b_e как число, а не массив
        b_e = model_e.coef_[0] 
        c_e = model_e.intercept_

        print(f"=== {cat.upper()} ===")
        print(f"Корреляция V и E: {corr_ve:.4f}")
        print(f"1. f(V, E) = {a:.2e}*V + {b:.2e}*E + ({c:.2e}) | R^2: {model_full.score(X_full, y):.4f}")
        print(f"2. f(E)    = {b_e:.2e}*E + ({c_e:.2e}) | R^2: {model_e.score(X_e, y):.4f}\n")

    plt.tight_layout()
    plt.suptitle('Сравнение моделей регрессии f(V, E) и f(E) с учетом корреляции', fontsize=18, y=1.05)
    plt.show()
