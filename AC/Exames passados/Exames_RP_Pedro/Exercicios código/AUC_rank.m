function [rank] = AUC_rank(Xtr, Ttr)

[n_data, n_dim] = size(Xtr);

AUC_values = [];

for i = 1:n_dim
    [FPR, FNR] = roc(Xtr(i,:),Ttr);
    
    SS = 1 - FNR;
    SP = 1 - FPR;
    
    AUC = sum(SS(2:end) .* abs(diff(FPR)));
    
    AUC_values = [AUC_values AUC];
end


[Y, I] = sort(AUC_values, 'descend');

rank = I;

end
