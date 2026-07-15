clc;close all;clear all
figure(1)
set(gcf,'unit','centimeters','position',[10,10,8,6.5])

f = 4; % frequency, hz
Omega = 2*3.14*f; % angular velocity, rad/s
a = 5; % raduis, um

colo = [
    53, 78, 151; 
    112, 163, 196;
    199, 229, 236; 
    245, 180, 111; 
    223, 91, 63
]/255;


opts = detectImportOptions('velocity_width.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data1 = readtable('velocity_width.txt', opts); 

D_2a = data1.('D_2a')';
U_U0 = data1.('U_U0')';
U_U0_errorbar = data1.('error_bar')';

errorbar(D_2a,U_U0,U_U0_errorbar,'o','LineWidth', 1.5,'color', colo(1,:),'markersize',4,'MarkerFaceColor',colo(1,:)); % experiment data

%
modelFun = @(beta, x) Omega * a * beta(1).*(1 - beta(2)./(x * 2*a))./(1 + beta(3)./(2*a*(x - 1)));
initialGuess = [1 1 1];
options = optimset('Display', 'iter', 'TolFun', 1e-12, 'TolX', 1e-12);
[beta1,~,~,~] = lsqcurvefit(modelFun, initialGuess, D_2a, U_U0, [], [], options);

D_fit = linspace(1.0, 4.4, 100);
U_fit = modelFun(beta1, D_fit);

hold on
plot(D_fit, U_fit, '-', 'LineWidth', 1.5,'color', colo(2,:)); % experiment fitting

%
opts = detectImportOptions('sim_theta0.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data2 = readtable('sim_theta0.txt', opts);

D_2a_sim = data2.('D_2a_sim')';
U_U0_sim = data2.('U_U0_sim')';

plot(D_2a_sim(1:3:end), U_U0_sim(1:3:end),'ko','markersize',5,'MarkerFaceColor',colo(5,:)); % simulation data

%
modelFun = @(beta, x) Omega * a * beta(1).*(1 - beta(2)./(x*2*a))./(1 + beta(3)./(2*a*(x - 1)));
initialGuess = [1 1 1];
options = optimset('Display', 'iter', 'TolFun', 1e-12, 'TolX', 1e-12);
[beta2,~,~,~] = lsqcurvefit(modelFun, initialGuess, D_2a_sim(2:end), U_U0_sim(2:end), [], [], options);

D_fit = linspace(1.0, max(D_2a_sim), 100);
U_fit = modelFun(beta2, D_fit);

plot(D_fit, U_fit, '-','LineWidth', 1.5,'color', colo(4,:)); % simulation fitting

xlim([1,4.5])
ylim([-1.6,0.8])
xticks([1,2,3,4])

ax = gca;
ax.XRuler.TickLabelGapOffset = -3;
ax.YRuler.TickLabelGapOffset = -1;
        
linewidth_gca = 0.8;      
fontsize_gca = 12;           
fontsize_label = 14;
fontsize_legend = 10; 

xlabel('\it D\rm/2\ita\rm','fontsize',fontsize_label,'FontName','Times New Roman')
ylabel('\it U\rm/\itU\rm_{0}','fontsize',fontsize_label,'FontName','Times New Roman')

h = legend({'exp.','exp. fitting (4.14)','sim.','sim. fitting (4.14)'},'FontName','Times New Roman');
h.Location = 'southeast';
h.Box = 'off';
h.ItemTokenSize = [10, 5];
set(h,'fontsize',fontsize_legend);

set(gca,'linewidth',linewidth_gca,'fontsize',fontsize_gca,'FontName','Times New Roman')
box on

%%
hfig = figure(1);
figWidth = 8;
figHeight = 6.5;
set(hfig,'PaperUnits','centimeters');
set(hfig,'PaperPosition',[0 0 figWidth figHeight]);
fileout = 'figure2c.';
print(hfig, '-dpng', '-r300', [fileout, '.png']);

'over'