# Implementação do algortimo ID3

# Nomes dos atributos e da classe
atributos = ["Color", "Fur", "Size"]
classe = "Class"

# Dados: cada linha é [Color, Fur, Size, Class]
dados = [
    ["brown", "ragged", "small", "well-behaved"],
    ["black", "ragged", "big", "dangerous"],
    ["black", "smooth", "big", "dangerous"],
    ["black", "curly", "small", "well-behaved"],
    ["white", "curly", "small", "well-behaved"],
    ["white", "smooth", "small", "dangerous"],
    ["red", "ragged", "big", "well-behaved"],
]

# Se preferires separar features (X) e etiquetas (y):
X = [linha[:-1] for linha in dados]
Y = [linha[-1] for linha in dados]

number_well_behaved=0;
for i in Y:
    if i="well-behaved"
        number_well_behaved=number_well_behaved+1

number_dangerous=0
        
