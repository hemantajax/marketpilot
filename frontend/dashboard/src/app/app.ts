import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterLink, RouterLinkActive, RouterOutlet],
  template: `
    <header class="border-bottom bg-white">
      <nav class="container d-flex align-items-center gap-4 py-3" aria-label="Main navigation">
        <a class="link-dark fw-semibold" routerLink="/" routerLinkActive
           [routerLinkActiveOptions]="{ exact: true }" ariaCurrentWhenActive="page">MarketPilot</a>
        <a routerLink="/watchlist" routerLinkActive="fw-semibold"
           ariaCurrentWhenActive="page">Watchlist</a>
      </nav>
    </header>
    <main class="container py-5">
      <router-outlet />
    </main>
  `,
})
export class App {}
