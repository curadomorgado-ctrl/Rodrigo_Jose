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
q0  = [0; 2*pi/3];               % tip starts at (0.20, 0.17), 15 cm from the wall
dq0 = [0; 0];
[x0, y0] = Gr2_Ex1_ForwardKinematics(q0, l1, l2);   % initial tip position
% Wall
xe  = 0.35;                      % wall position [m]
kex = 1000;                      % wall stiffness [N/m]
Tsim = '1';
xw = [xe xe];  yw = [0 0.4];     % wall line for the plot

%% 1) Free space, compliant design (surgeon pulls, wall not reached)
Xd = [x0; y0];
Kp = diag([100 100]);  Kd = diag([10 10]);
Fs = [-5; 5];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Free space, compliant design', '$K_p = 100,\ K_d = 10,\ F_s = [-5\ 5]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);
%% 2) Free space, stiff design
Xd = [x0; y0];
Kp = diag([10000 10000]);  Kd = diag([100 100]);
Fs = [-5; 5];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Free space, stiff design', '$K_p = 10000,\ K_d = 100,\ F_s = [-5\ 5]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);

%% 3) Approach and contact, compliant design (kpx << kex)
Xd = [0.40; y0];                 % desired position, behind the wall
Kp = diag([100 100]);  Kd = diag([10 10]);
Fs = [0; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Approach and contact, compliant design', '$K_p = 100,\ K_d = 10,\ F_s = [0\ 0]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);
%% 4) Approach and contact, stiff design (kpx >> kex)
Xd = [0.40; y0];
Kp = diag([10000 10000]);  Kd = diag([100 100]);
Fs = [0; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Approach and contact, stiff design', '$K_p = 10000,\ K_d = 100,\ F_s = [0\ 0]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);

%% 5) Contact, compliant design (surgeon pushes the wall)
Xd = [0.40; y0];
Kp = diag([100 100]);  Kd = diag([10 10]);
Fs = [10; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Contact, compliant design', '$K_p = 100,\ K_d = 10,\ F_s = [10\ 0]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);
%% 6) Contact, stiff design (surgeon pushes the wall)
Xd = [0.40; y0];
Kp = diag([10000 10000]);  Kd = diag([100 100]);
Fs = [10; 0];
out = sim(modelo, 'StopTime', Tsim);
Gr2_PlotRobot(out, l1, l2, xw, yw, '2.9) Contact, stiff design', '$K_p = 10000,\ K_d = 100,\ F_s = [10\ 0]^T$');
MarkEquilibrium(Xd, Fs, Kp, xe, kex);

%% Local function: marks xe, xd and x_inf on the robot plot (as in slide 200)
function MarkEquilibrium(Xd, Fs, Kp, xe, kex)
kp = Kp(1,1);
xinf = Xd(1) + Fs(1)/kp;                              % free space: Kp*(Xd - X) + Fs = 0
if xinf > xe
    xinf = (kp*Xd(1) + Fs(1) + kex*xe)/(kp + kex);    % contact: (5.14) plus Fs
end
ax = findobj(gcf, 'Type', 'axes');
ax = ax(end);                                         % robot subplot (left)
hold(ax, 'on');
xline(ax, xe,    'g-',  'x_e',      'LabelVerticalAlignment', 'bottom');
xline(ax, xinf,  'b-.', 'x_\infty', 'LabelVerticalAlignment', 'middle');
xline(ax, Xd(1), 'r:',  'x_d',      'LabelVerticalAlignment', 'top');
plot(ax, Xd(1), Xd(2), 'rx', 'MarkerSize', 10, 'LineWidth', 2);
axis(ax, [-0.05 0.5 -0.1 0.45]);                      % zoom on the task
ax.Legend.Location = 'northwest';
end
