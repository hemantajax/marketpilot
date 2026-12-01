import { Routes } from '@angular/router';

import { Landing } from './landing/landing';

export const routes: Routes = [
  { path: '', pathMatch: 'full', component: Landing, title: 'MarketPilot' },
  {
    path: 'watchlist',
    title: 'Watchlist | MarketPilot',
    loadComponent: () => import('./features/watchlist/watchlist').then((module) => module.Watchlist),
  },
  {
    path: 'analysis/:exchange/:symbol',
    title: 'Indicators | MarketPilot',
    loadComponent: () => import('./features/analysis/analysis').then((module) => module.Analysis),
  },
  {
    path: 'scanner',
    title: 'Buy scanner | MarketPilot',
    loadComponent: () => import('./features/scanner/scanner').then((module) => module.Scanner),
  },
  {
    path: 'positions',
    title: 'Position monitor | MarketPilot',
    loadComponent: () => import('./features/positions/positions').then((module) => module.Positions),
  },
  {
    path: 'paper-trading',
    title: 'Paper trading | MarketPilot',
    loadComponent: () => import('./features/paper-trading/paper-trading').then((module) => module.PaperTrading),
  },
  {
    path: 'research',
    title: 'Research | MarketPilot',
    loadComponent: () => import('./features/research/research').then((module) => module.Research),
  },
  {
    path: 'integrations',
    title: 'Integrations | MarketPilot',
    loadComponent: () => import('./features/integrations/integrations').then((module) => module.Integrations),
  },
  { path: '**', redirectTo: '' },
];
