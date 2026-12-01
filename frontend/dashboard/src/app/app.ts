import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterLink, RouterLinkActive, RouterOutlet],
  template: `
    <header class="border-bottom bg-white">
      <nav class="container d-flex flex-wrap align-items-center gap-3 py-3" aria-label="Main navigation">
        <a class="link-dark fw-semibold" routerLink="/" routerLinkActive
           [routerLinkActiveOptions]="{ exact: true }" ariaCurrentWhenActive="page">MarketPilot</a>
        @for (item of navigation; track item.path) {
          <a [routerLink]="item.path" routerLinkActive="fw-semibold"
             ariaCurrentWhenActive="page">{{ item.label }}</a>
        }
      </nav>
    </header>
    <main class="container py-5">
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
