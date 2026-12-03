function [MeanF1, StdF1]=optimize_svm(Xtr,Ttr,Cs,n_runs)

f1 = zeros(n_runs, numel(Cs)); 

for n = 1:n_runs

    idx = randperm(data.num_data);
    n_trn = ceil(data.num_data * p_trn);

    % Training dataset
    trn.X = Xtr(:, idx(1:n_trn));
    trn.y = Ttr(idx(1:n_trn));
    trn.dim = 2;
    trn.num_data = n_trn;

    % Test dataset
    tst.X = Xtr(:, idx(n_trn+1:end));
    tst.y = Ttr(idx(n_trn+1:end));
    tst.dim = 2;
    tst.num_data = data.num_data - n_trn;

    for c = 1:numel(Cs)
        
        model = fitcsvm(trn.X',trn.y','KernelFunction','linear','BoxConstraint',C(c),'Solver','SMO');
        y_predicted = predict(model,tst.X');
        
        cm = confusionmat(y_predicted, tst.y); 
        TP = cm(1,1);
        FP = cm(1,2);
        FN = cm(2,1);
        TN = cm(2,2);
        
        recall = TP/(TP + FN);
        precision = TP/(TP + FP);
        beta = 1;
        f_score = ((1+beta^2)*(precision*recall))/(beta^2 * precision + recall);
        f1(n,c) = f_score;
       
    end
end

MeanF1 = mean(f1);
StdF1 = std(f1);

end