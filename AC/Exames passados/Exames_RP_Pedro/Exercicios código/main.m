%% EXERCICIOS EXAMES

%% Dataset

path = '/Users/joana/Documents/Universidade/2.º semestre/Reconhecimento de Padrões/Aulas práticas/PRTools/DATASETS/BREAST_TISSUE.XLS';

[xls_data, col_names, raw] = xlsread(path, 'Data');

data.X = xls_data(1:end-4,:)';

c = raw(2:end-4,1);
data.y = ones(1,size(data.X,2));
for i = 1:numel(c)
    if strcmp(c(i),'car')
        data.y(i) = 2;
    end
end

data.dim = size(data.X,1);
data.num_data = size(data.X,2);
data.name = 'Breast Tissue dataset';

%% Exame Normal 2019

n_runs = 10;
c_pot = -10:10; % exponent values for the cost
Cs = 2.^c_pot;

[MeanF1, StdF1] = optimize_svm(Xtr, Ttr, Cs, n_runs);



