import numpy as np
import scipy.io as sio
import matplotlib.pyplot as plt

# ---------- carregar dados ----------
caminho = r"C:\Users\josem\OneDrive\Ambiente de Trabalho\Zé Miguel\UNIVERSIDADE\5ANO\Rodrigo_Jose\AC\Semana12\StairData.mat"
d = sio.loadmat(caminho)["data"][0, 0]

X = np.array(d["X"], dtype=float)
if X.shape[0] == 2:  # se vier como 2 x N, transpor para N x 2
    X = X.T
y = np.array(d["y"], dtype=float).ravel()

y = np.where(y == np.unique(y)[0], -1, 1)  # labels para -1 / +1
print("X:", X.shape, " y:", y.shape)


# ---------- funcao de treino ----------
def adaboost_train(X, y, M):
    N = len(y)
    w = np.ones(N) / N
    modelo = []
    for m in range(M):
        # procurar o melhor decision stump (feature j, limiar T, sinal s)
        melhor_erro = 1
        for j in range(2):
            for T in np.unique(X[:, j]):
                for s in [1, -1]:
                    pred = s * np.where(X[:, j] <= T, 1, -1)
                    erro = np.sum(w[pred != y])
                    if erro < melhor_erro:
                        melhor_erro, melhor = erro, (j, T, s)
        j, T, s = melhor
        alpha = 0.5 * np.log((1 - melhor_erro) / max(melhor_erro, 1e-10))
        pred = s * np.where(X[:, j] <= T, 1, -1)
        w = w * np.exp(-alpha * y * pred)  # atualizar pesos
        w = w / np.sum(w)  # normalizar
        modelo.append((alpha, j, T, s))
    return modelo


# ---------- funcao de teste ----------
def adaboost_test(modelo, X):
    soma = np.zeros(len(X))
    for alpha, j, T, s in modelo:
        soma += alpha * s * np.where(X[:, j] <= T, 1, -1)
    return np.sign(soma)


# ---------- correr com 1, 5 e 10 weak learners ----------
for M in [1, 5, 10]:
    modelo = adaboost_train(X, y, M)
    y_pred = adaboost_test(modelo, X)
    acc = np.mean(y_pred == y)
    print(f"M = {M:2d}  ->  accuracy = {acc:.3f}")

    plt.figure()
    plt.scatter(X[y == -1, 0], X[y == -1, 1], c="blue", s=5, label="w1")
    plt.scatter(X[y == 1, 0], X[y == 1, 1], c="red", s=5, label="w2")
    plt.scatter(
        X[y_pred == -1, 0],
        X[y_pred == -1, 1],
        facecolors="none",
        edgecolors="blue",
        label="Pred. w1",
    )
    plt.scatter(
        X[y_pred == 1, 0],
        X[y_pred == 1, 1],
        facecolors="none",
        edgecolors="red",
        label="Pred. w2",
    )
    plt.title(f"AdaBoost M = {M}  (accuracy = {acc:.3f})")
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.legend()

plt.show()
