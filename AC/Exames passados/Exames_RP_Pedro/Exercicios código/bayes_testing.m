function [out, SS, SP] = bayes_testing(Xte, Tte, model)

out = quadclass(Xte, model); % compute prediction  

cm = confusionmat(out, Tte); 
TN = cm(1,1);
FP = cm(1,2);
FN = cm(2,1);
TP = cm(2,2);

SS = TP/(TP + FN);
SP = TN/(TN + FP);

end