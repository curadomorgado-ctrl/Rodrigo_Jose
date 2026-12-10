function [ss, sp] = min_dist_testing(Xte, Tte, model)

n = size(Xte,2);
y_predicted = zeros(1, n);

for i = 1:n
    
    g1 = model.g1(Xte(:,i));
    g2 = model.g2(Xte(:,i));
    d = model.d(Xte(:,i));
    
    if(g1 >= g2 && d >= 0)
        y_predicted(i) = 1;
    else
        y_predicted(i) = 2;
    end
end

cm = confusionmat(y_predicted, Tte); 
TN = cm(1,1);
FP = cm(1,2);
FN = cm(2,1);
TP = cm(2,2);

SS = TP/(TP + FN);
SP = TN/(TN + FP);

end
