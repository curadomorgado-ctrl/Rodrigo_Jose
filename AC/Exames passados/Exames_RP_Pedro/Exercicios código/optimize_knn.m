function [MeanF1, StdF1] = optimize_knn(Xtr,Ttr,Ks,n_runs)

f1 = zeros(n_runs, numel(Ks)); 

for i = 1:n_runs

    idx = randperm(data.num_data);
    n_trn = ceil(data.num_data * p_trn);

    % Training dataset
    trn.X = Xtr(:, idx(1:n_trn));
    trn.y = Ttr(idx(1:n_trn));
    trn.dim = 2;

    % Test dataset
    tst.X = Xtr(:, idx(n_trn+1:end));
    tst.y = Ttr(idx(n_trn+1:end));
    tst.dim = 2;
    
    for j = 1:numel(Ks)
        clear model
        model = knnrule(trn, Ks(j));
        y_predicted = knnclass(tst.X, model);

        cm = confusionmat(y_predicted, tst.y); 
        TN = cm(1,1);
        FP = cm(1,2);
        FN = cm(2,1);
        TP = cm(2,2);
        
        recall = TP/(TP + FN);
        precision = TP/(TP + FP);
        beta = 1;
        f_score = ((1+beta^2)*(precision*recall))/(beta^2 * precision + recall);
        f1(i,j) = f_score;       
    end
end

MeanF1 = mean(f1);
StdF1 = std(f1);

end

