function model = bayes_training(Xtr, Ttr)

ix_w1 = find(Ttr == 1);
ix_w2 = find(Ttr == 2);

mu1 = mean(Xtr(:,ix_w1),2);
mu2 = mean(Xtr(:,ix_w2),2);

data_train.X = Xtr;
data_train.y = Ttr;

model = mlcgmm(data_train); % estimates Gaussian mixture model
model = bayesdf(model); % computes Bayes decision boundary (quadratic)

end