import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterLink, RouterLinkActive, RouterOutlet],
  template: `
    <header class="app-header">
      <nav class="container app-navigation" aria-label="Main navigation">
        <a class="app-brand" routerLink="/" routerLinkActive
           [routerLinkActiveOptions]="{ exact: true }" ariaCurrentWhenActive="page">MarketPilot</a>
        @for (item of navigation; track item.path) {
          <a class="app-nav-link" [routerLink]="item.path" routerLinkActive
             ariaCurrentWhenActive="page">{{ item.label }}</a>
        }
      </nav>
    </header>
    <main class="container app-content">
      <router-outlet />
    </main>
  `,
})
export class App {
  protected readonly navigation = [
    { path: '/watchlist', label: 'Watchlist' },
    { path: '/scanner', label: 'Scanner' },
    { path: '/positions', label: 'Positions' },
    { path: '/paper-trading', label: 'Paper trading' },
    { path: '/research', label: 'Research' },
    { path: '/integrations', label: 'Integrations' },
  ];
}
