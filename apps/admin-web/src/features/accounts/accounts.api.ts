/**
 * PUNTO DE INTEGRACIÓN — Cuentas registradas desde la app móvil.
 */
import { apiRequest } from '../../shared/api/client';
import type { AppAccountsResponse } from './account.types';

/**
 * GET /app-accounts → AppAccountsResponse (más reciente primero). Permiso: accounts:view.
 * Solo lectura. El backend filtra y enmascara según el rol.
 */
export function listAppAccounts(): Promise<AppAccountsResponse> {
  return apiRequest<AppAccountsResponse>({ path: '/app-accounts' });
}
