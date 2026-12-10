function model = min_dist_training(Xtr, Ttr, metric)

% Separate patterns
ix_w1 = find(Ttr == 1);
ix_w2 = find(Ttr == 2);

% Class Prototypes
mu1 = mean(Xtr(:,ix_w1),2);
mu2 = mean(Xtr(:,ix_w2),2);

if strcmp(metric, "euc")

    % Class discriminants
    g1 = @(x) mu1' * x -(0.5 * mu1' * mu1);
    g2 = @(x) mu2' * x -(0.5 * mu2' * mu2);

    % Decision Function
    d = @(x) (mu1-mu2)' * (x - 0.5*(mu1+mu2));
    
elseif strcmp(metric, "mah")

    %Covariance
    C1 = cov(data.X(:, ix_w1)');
    C2 = cov(data.X(:, ix_w2)');

    %Pooled Covariance and its inverse
    C = (C1+C2)./2;
    C_inv = C^-1;

    % Class discriminants
    g1 = @(x) mu1' * C_inv * x -(0.5 * mu1' * C_inv * mu1);
    g2 = @(x) mu2' * C_inv * x -(0.5 * mu2' * C_inv * mu2);

    % Decision Function
    d = @(x) (mu1-mu2)' * C_inv * (x - 0.5*(mu1+mu2));
end

% Model structure
model = struct;
model.mu1 = mu1;
model.mu2 = mu2;
model.g1 = g1;
model.g2 = g2;
model.d = d;

end

