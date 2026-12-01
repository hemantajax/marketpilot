import { Routes } from '@angular/router';

import { Landing } from './landing/landing';

export const routes: Routes = [
  { path: '', pathMatch: 'full', component: Landing, title: 'MarketPilot' },
  {
    path: 'watchlist',
    title: 'Watchlist | MarketPilot',
    loadComponent: () => import('./features/watchlist/watchlist').then((module) => module.Watchlist),
  },
  { path: '**', redirectTo: '' },
];
