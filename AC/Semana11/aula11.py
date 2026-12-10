# -*- coding: utf-8 -*-
"""
Aprendizagem Computacional (ML) 2026/2027 - Practical Exercises Week #11
Decision Tree Classification - cardiacRisk.csv

Cada secção começa com "# %%" (células no VS Code / Spyder / Jupyter).
Corre tudo de seguida com:  python practical12_decision_tree.py
"""

# %% ======================================================================
# Secção 0 - Imports e configuração
# ========================================================================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    ConfusionMatrixDisplay,
)

import os

# Procura o CSV na mesma pasta do script (funciona seja qual for a pasta de onde corres)
try:
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:  # em Jupyter/células interativas não existe __file__
    SCRIPT_DIR = os.getcwd()
CSV_PATH = os.path.join(SCRIPT_DIR, "cardiacRisk.csv")
RANDOM_STATE = 42
TEST_SIZE = 0.3


# %% ======================================================================
# Secção 1 - Carregar os dados
# ========================================================================
df = pd.read_csv(CSV_PATH)
print("Dimensões:", df.shape)
print(df.head())
print(df.describe())

# Nota: há idades = -1 (valor em falta). Substituímos pela mediana das idades válidas.
n_missing = (df["Age"] < 0).sum()
print(f"\nIdades em falta (-1): {n_missing}")
df.loc[df["Age"] < 0, "Age"] = df.loc[df["Age"] >= 0, "Age"].median()


# %% ======================================================================
# Secção 2 - Selecionar amostras (X) e alvos (y) e codificar a classe em 0/1
# ========================================================================
feature_names = ["Gender", "Age", "HR", "SBP", "ST", "CRT"]
X = df[feature_names].values
y_raw = df["Event"].values

# LabelEncoder garante que a classe fica em {0, 1} (útil se viesse como texto/±1)
le = LabelEncoder()
y = le.fit_transform(y_raw)
print(
    "Classes originais -> codificadas:", dict(zip(le.classes_, range(len(le.classes_))))
)
print("Distribuição das classes:", np.bincount(y))


# %% ======================================================================
# Secção 3 - Divisão treino / teste
# ========================================================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE
)
print(f"Treino: {X_train.shape[0]} amostras | Teste: {X_test.shape[0]} amostras")


# %% ======================================================================
# Secção 4 - Função de métricas (Accuracy, Specificity, Sensitivity, Precision, F1)
# ========================================================================
def compute_metrics(y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return {
        "Accuracy": accuracy_score(y_true, y_pred),  # (TP+TN)/total
        "Specificity": tn / (tn + fp) if (tn + fp) else 0.0,  # TN/(TN+FP)
        "Sensitivity": recall_score(y_true, y_pred),  # TP/(TP+FN)
        "Precision": precision_score(y_true, y_pred, zero_division=0),  # TP/(TP+FP)
        "F1-score": f1_score(y_true, y_pred),
    }


def print_metrics(name, m):
    print(f"\n--- {name} ---")
    for k, v in m.items():
        print(f"  {k:<12}: {v:.3f}")


# %% ======================================================================
# Secção 5 - Árvore de decisão base (parâmetros por defeito) e plot
# ========================================================================
tree_default = DecisionTreeClassifier(random_state=RANDOM_STATE)
tree_default.fit(X_train, y_train)
print(
    f"\nÁrvore por defeito: profundidade={tree_default.get_depth()}, "
    f"folhas={tree_default.get_n_leaves()}"
)

plt.figure(figsize=(22, 10))
plot_tree(
    tree_default,
    feature_names=feature_names,
    class_names=["No event", "Event"],
    filled=True,
    rounded=True,
    fontsize=6,
)
plt.title("Decision Tree - parâmetros por defeito (sem limite de profundidade)")
plt.tight_layout()
plt.savefig(os.path.join(SCRIPT_DIR, "tree_default.png"), dpi=150)
plt.show()

print_metrics(
    "Default tree - TREINO", compute_metrics(y_train, tree_default.predict(X_train))
)
print_metrics(
    "Default tree - TESTE", compute_metrics(y_test, tree_default.predict(X_test))
)
# Repara: no treino ~100% (overfitting); no teste o desempenho cai.


# %% ======================================================================
# Secção 6 - Experimentar diferentes hiperparâmetros
# ========================================================================
configs = [
    {"criterion": "gini", "max_depth": None},
    {"criterion": "gini", "max_depth": 2},
    {"criterion": "gini", "max_depth": 3},
    {"criterion": "gini", "max_depth": 5},
    {"criterion": "entropy", "max_depth": 3},
    {"criterion": "entropy", "max_depth": 5},
    {"criterion": "gini", "max_depth": None, "min_samples_leaf": 10},
    {"criterion": "gini", "max_depth": None, "min_samples_split": 20},
    {"criterion": "gini", "max_depth": None, "ccp_alpha": 0.01},
    {"criterion": "gini", "max_depth": 4, "class_weight": "balanced"},
]

rows = []
for cfg in configs:
    clf = DecisionTreeClassifier(random_state=RANDOM_STATE, **cfg)
    clf.fit(X_train, y_train)
    m = compute_metrics(y_test, clf.predict(X_test))
    m["Train Acc"] = accuracy_score(y_train, clf.predict(X_train))
    m["Depth"] = clf.get_depth()
    m["Leaves"] = clf.get_n_leaves()
    m["Config"] = ", ".join(f"{k}={v}" for k, v in cfg.items())
    rows.append(m)

results = pd.DataFrame(rows).set_index("Config")
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", None)
pd.set_option("display.max_colwidth", 70)
print("\nResultados no conjunto de TESTE:")
print(results.round(3))


# %% ======================================================================
# Secção 7 - Efeito de max_depth (curva treino vs teste)
# ========================================================================
depths = range(1, 16)
train_acc, test_acc = [], []
for d in depths:
    clf = DecisionTreeClassifier(max_depth=d, random_state=RANDOM_STATE).fit(
        X_train, y_train
    )
    train_acc.append(accuracy_score(y_train, clf.predict(X_train)))
    test_acc.append(accuracy_score(y_test, clf.predict(X_test)))

plt.figure(figsize=(7, 4))
plt.plot(depths, train_acc, "o-", label="Treino")
plt.plot(depths, test_acc, "s-", label="Teste")
plt.xlabel("max_depth")
plt.ylabel("Accuracy")
plt.title("Accuracy vs profundidade da árvore")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(SCRIPT_DIR, "depth_curve.png"), dpi=150)
plt.show()


# %% ======================================================================
# Secção 8 - Melhor árvore: plot, regras e importância das features
# ========================================================================
best_cfg = results["F1-score"].idxmax()
best_params = configs[list(results.index).index(best_cfg)]
print(f"\nMelhor configuração (F1 no teste): {best_cfg}")

best_tree = DecisionTreeClassifier(random_state=RANDOM_STATE, **best_params).fit(
    X_train, y_train
)

plt.figure(figsize=(16, 8))
plot_tree(
    best_tree,
    feature_names=feature_names,
    class_names=["No event", "Event"],
    filled=True,
    rounded=True,
    fontsize=8,
)
plt.title(f"Melhor árvore: {best_cfg}")
plt.tight_layout()
plt.savefig(os.path.join(SCRIPT_DIR, "tree_best.png"), dpi=150)
plt.show()

print("\nRegras da árvore:")
print(export_text(best_tree, feature_names=feature_names))

importances = pd.Series(
    best_tree.feature_importances_, index=feature_names
).sort_values()
importances.plot.barh(figsize=(6, 3.5), title="Importância das features")
plt.tight_layout()
plt.savefig(os.path.join(SCRIPT_DIR, "feature_importance.png"), dpi=150)
plt.show()


# %% ======================================================================
# Secção 9 - Métricas finais e matriz de confusão
# ========================================================================
y_pred = best_tree.predict(X_test)
print_metrics("Melhor árvore - TESTE", compute_metrics(y_test, y_pred))

ConfusionMatrixDisplay(
    confusion_matrix(y_test, y_pred), display_labels=["No event", "Event"]
).plot(cmap="Blues")
plt.title("Matriz de confusão (teste)")
plt.tight_layout()
plt.savefig(os.path.join(SCRIPT_DIR, "confusion_matrix.png"), dpi=150)
plt.show()
