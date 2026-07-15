clc;close all;clear all
figure(1);
set(gcf,'unit','centimeters','position',[10,10,8,6.5]) 

f = 4; % frequency, hz
Omega = 2*3.14*f; % angular velocity, rad/s
a = 5; % raduis, um

colo = [
    96, 129, 182;
    100, 161, 100;
    181, 110, 47;
    194, 62, 28;
    120, 32, 110;
]/255;

%
opts = detectImportOptions('pi_3.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data1 = readtable('pi_3.txt', opts); 

xc_2a_pi_3 = data1.('xc_2a')';
U_U0_pi_3 = data1.('U_U0')';

p3 = plot(xc_2a_pi_3, U_U0_pi_3, 'ko','markersize',5,'MarkerFaceColor',colo(3,:)); % pi/3

% 
opts = detectImportOptions('pi_2.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data2 = readtable('pi_2.txt', opts); 

xc_2a_pi_2 = data2.('xc_2a')';
U_U0_pi_2 = data2.('U_U0')';

hold on
p4 = plot(xc_2a_pi_2, U_U0_pi_2, 'ks','markersize',6,'MarkerFaceColor',colo(2,:)); % pi/2

% 
opts = detectImportOptions('2pi_3.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data3 = readtable('2pi_3.txt', opts); 

xc_2a_2pi_3 = data3.('xc_2a')';
U_U0_2pi_3 = data3.('U_U0')';

p5 = plot(xc_2a_2pi_3, U_U0_2pi_3, 'k<','markersize',5,'MarkerFaceColor',colo(1,:)); % 2pi/3

%
opts = detectImportOptions('sim_theta120.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data4 = readtable('sim_theta120.txt', opts); 

xc_2a_sim = data4.('xc_2a')';
U_U0_sim = data4.('U_U0')';

s5 = plot(xc_2a_sim, U_U0_sim, '<','Color',colo(1,:),'markersize',5,'LineWidth', 0.9); % simulation

%
x = xc_2a_2pi_3';
U = U_U0_2pi_3';

params = [ones(size(x)), -1./(x.^2)] \ (U/(Omega * a));

alpha1 = params(1);
alpha2 = params(2);

X_fit = -11:0.01:0;
U_fit = Omega * a * (alpha1 - alpha2 ./ X_fit.^2);

f5 = plot(X_fit, U_fit, 'r-', 'LineWidth', 1.5,'color',colo(1,:)); % 2pi/3, experiment fitting 

%
xlim([-10.8,0])
ylim([0,1.1])
xticks([-10,-6,-2])
         
linewidth_gca = 0.8;     
fontsize_gca = 12;          
fontsize_label = 14;  
fontsize_legend = 10; 

xlabel('\it x\rm_c/2\ita ','fontsize',fontsize_label,'FontName','Times New Roman')
ylabel('\it U\rm/\itU\rm_{0}','fontsize',fontsize_label,'FontName','Times New Roman')

text(-10,0.3,{'\theta'},'Color','black','fontsize',fontsize_legend,'HorizontalAlignment','center','FontName','Times New Roman')

ax = gca;
ax.XRuler.TickLabelGapOffset = -3;
ax.YRuler.TickLabelGapOffset = -1;

h = legend([p3,p4,p5,s5,f5],{'\pi/3','\pi/2','2\pi/3','2\pi/3, sim.','2\pi/3, exp. fitting (4.9)'},'FontName','Times New Roman');
h.NumColumns = 1;
h.Position = [0.29,0.22,0.4,0.3];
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
fileout = 'Fig2a.';
print(hfig, '-dpng', '-r300', [fileout, '.png']);

'over'
