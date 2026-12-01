import { provideHttpClient } from '@angular/common/http';
import { bootstrapApplication } from '@angular/platform-browser';

import { Dashboard } from './app/dashboard/dashboard';

bootstrapApplication(Dashboard, { providers: [provideHttpClient()] }).catch(console.error);
