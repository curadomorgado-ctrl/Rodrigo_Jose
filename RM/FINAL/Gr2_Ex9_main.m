%% Group 2 - Ex 9: compliance control with a virtual wall
% tau_c = J'*[Kp*(Xd - X) - Kd*dX] + g(q)                  (5.6)
% Wall: Fe = kex*(x - xe) for x > xe                       (5.9)
clear all; clc; close all;
modelo = 'Gr2_Ex9_2LinkRobot_Compliance';   % Simulink model

% Robot parameters [m1 m2 l1 l2 g0 Fv]
m1 = 0.3;  m2 = 0.1;  
l1 = 0.3;  l2 = 0.2;  
g0 = 9.8;  Fv = 0.04;
modelParameters = [m1 m2 l1 l2 g0 Fv];

q0  = [0; pi/2];                 % tip starts at (0.3, 0.2), in free space
dq0 = [0; 0];

% Wall and task
xe  = 0.35;                      % wall position [m]
kex = 1000;                      % wall stiffness [N/m]
Xd  = [0.40; 0.20];              % desired position, behind the wall
Tsim = '3';
xw = [xe xe];  yw = [0 0.4];     % wall line for the plot

%% 1) Compliant design (kpx << kex)
Kp = diag([100 100]);  Kd = diag([10 10]);
Fs = [0; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Compliant design', '$K_p = 100,\ K_d = 10,\ F_s = [0\ 0]^T$');

%% 2) Stiff design (kpx >> kex)
Kp = diag([10000 10000]);  Kd = diag([100 100]);
Fs = [0; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Stiff design', '$K_p = 10000,\ K_d = 100,\ F_s = [0\ 0]^T$');

%% 3) Compliant design with surgeon force
Kp = diag([100 100]);  Kd = diag([10 10]);
Fs = [-10; 5];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Compliant design with surgeon force', '$K_p = 100,\ K_d = 10,\ F_s = [-10\ 5]^T$');

%% 4) Stiff design with surgeon force
Kp = diag([10000 10000]);  Kd = diag([100 100]);
Fs = [-10; 5];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Stiff design with surgeon force', '$K_p = 10000,\ K_d = 100,\ F_s = [-10\ 5]^T$');