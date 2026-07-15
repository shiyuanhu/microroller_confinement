clc;close all;clear all
figure(1);
set(gcf,'unit','centimeters','position',[10,10,8,6.5])

colo = [
    96, 129, 182;
    100, 161, 100;
    181, 110, 47;
    194, 62, 28;
    120, 32, 110;
]/255;

%
opts = detectImportOptions('pi_6.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data1 = readtable('pi_6.txt', opts); 

xc_2a_pi_6 = data1.('xc_2a')';
U_U0_pi_6 = data1.('U_U0')';

p1 = plot(xc_2a_pi_6, U_U0_pi_6, 'k>','markersize',5,'MarkerFaceColor',colo(5,:)); % pi/6

% 
opts = detectImportOptions('pi_4.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data2 = readtable('pi_4.txt', opts); 

xc_2a_pi_4 = data2.('xc_2a')';
U_U0_pi_4 = data2.('U_U0')';

hold on
p2 = plot(xc_2a_pi_4, U_U0_pi_4, 'kd','markersize',5,'MarkerFaceColor',colo(4,:)); % pi/4

%
opts = detectImportOptions('sim_theta30.txt', 'Delimiter', {' ', '\t'});
opts.VariableNamesLine = 1;
opts.DataLine = 2;
data4 = readtable('sim_theta30.txt', opts); 

xc_2a_sim = data4.('xc_2a')';
U_U0_sim = data4.('U_U0')';

s1 = plot(xc_2a_sim, U_U0_sim, '>','Color',colo(5,:),'markersize',5,'LineWidth', 0.9); % simulation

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

h = legend([p1,p2,s1],{'\pi/6','\pi/4','\pi/6, sim.'},'FontName','Times New Roman');
h.NumColumns = 1;
h.Position = [0.16,0.27,0.4,0.2];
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
fileout = 'figure2b.';
print(hfig, '-dpng', '-r300', [fileout, '.png']);

'over'