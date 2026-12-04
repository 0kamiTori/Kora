/**
 * PUNTO DE INTEGRACIÓN — Solicitudes de conductora enviadas desde la app móvil.
 */
import { apiRequest } from '../../shared/api/client';
import type {
  ApplicationDecision,
  DriverApplicationDetail,
  DriverApplicationsResponse,
} from './application.types';

/** GET /driver-applications → pendientes primero. Permiso: drivers:view. */
export function listDriverApplications(): Promise<DriverApplicationsResponse> {
  return apiRequest<DriverApplicationsResponse>({ path: '/driver-applications' });
}

/**
 * GET /driver-applications/:id → detalle con números completos e historial.
 * Permiso: drivers:review. El backend registra la consulta en la bitácora.
 */
export function getDriverApplication(id: string): Promise<DriverApplicationDetail> {
  return apiRequest<DriverApplicationDetail>({
    path: `/driver-applications/${encodeURIComponent(id)}`,
  });
}

/**
 * POST /driver-applications/:id/decision. Permiso: drivers:review.
 * `reason` es obligatorio para pedir correcciones o rechazar.
 */
export function decideDriverApplication(
  id: string,
  decision: ApplicationDecision,
  reason?: string,
): Promise<DriverApplicationDetail> {
  return apiRequest<DriverApplicationDetail>({
    method: 'POST',
    path: `/driver-applications/${encodeURIComponent(id)}/decision`,
    body: { decision, reason: reason ?? null },
  });
}
