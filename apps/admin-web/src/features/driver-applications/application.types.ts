import type { BadgeDescriptor } from '../../shared/ui/StatusBadge';
import type { EntityId, ISODateString } from '../../shared/types/common.types';

/** Estado de una solicitud de conductora enviada desde la app. Lo decide administración. */
export type ApplicationStatus =
  | 'pending'
  | 'corrections'
  | 'rejected'
  | 'appeal_pending'
  | 'approved';

export type ApplicationDecision = 'approve' | 'corrections' | 'reject';

/** Fila de la lista. El número de documento llega enmascarado. */
export interface DriverApplication {
  id: EntityId;
  accountId: EntityId;
  displayName: string;
  legalName: string;
  documentType: string;
  documentNumberMasked: string;
  status: ApplicationStatus;
  vehicle: { plate: string; brand: string; model: string; year: number; color: string };
  appealsUsed: number;
  submittedAt: ISODateString;
  updatedAt: ISODateString;
  decidedAt: ISODateString | null;
  decidedBy: string | null;
  decisionReason: string | null;
  nextApplicationAt: ISODateString | null;
}

export type ApplicationEventKind =
  | 'submitted'
  | 'resubmitted'
  | 'corrections_requested'
  | 'rejected'
  | 'appealed'
  | 'approved';

export interface ApplicationEvent {
  id: EntityId;
  kind: ApplicationEventKind;
  actor: string;
  note: string | null;
  createdAt: ISODateString;
}

/** Detalle para quien decide: incluye los números completos y el historial. */
export interface DriverApplicationDetail extends DriverApplication {
  documentNumber: string;
  licenseNumber: string;
  licenseCategory: string;
  licenseExpiresOn: string;
  authorizationVersion: string;
  authorizedAt: ISODateString;
  events: ApplicationEvent[];
}

export interface DriverApplicationsResponse {
  /** `false` si la base todavía no tiene las tablas de solicitudes de la app. */
  connected: boolean;
  items: DriverApplication[];
}

export const APPLICATION_STATUS: Readonly<Record<ApplicationStatus, BadgeDescriptor>> = {
  pending: { tone: 'warning', label: 'Por revisar' },
  appeal_pending: { tone: 'warning', label: 'Apelación por revisar' },
  corrections: { tone: 'info', label: 'En corrección' },
  rejected: { tone: 'danger', label: 'Rechazada' },
  approved: { tone: 'success', label: 'Aprobada' },
};

export const APPLICATION_EVENT_LABELS: Readonly<Record<ApplicationEventKind, string>> = {
  submitted: 'Solicitud enviada',
  resubmitted: 'Solicitud corregida y reenviada',
  corrections_requested: 'Se pidieron correcciones',
  rejected: 'Solicitud rechazada',
  appealed: 'Apelación presentada',
  approved: 'Solicitud aprobada',
};

export const DOCUMENT_TYPE_LABELS: Readonly<Record<string, string>> = {
  CC: 'Cédula de ciudadanía',
  CE: 'Cédula de extranjería',
  PPT: 'Permiso por protección temporal',
};

export const isAwaitingDecision = (status: ApplicationStatus): boolean =>
  status === 'pending' || status === 'appeal_pending';

export const MAX_APPEALS = 2;

type ReviewState = Pick<DriverApplication, 'status' | 'appealsUsed'>;

export function isFinalRejection(application: ReviewState): boolean {
  return application.status === 'rejected' && application.appealsUsed === MAX_APPEALS;
}

export function applicationBadge(application: ReviewState): BadgeDescriptor {
  if (isFinalRejection(application)) return { tone: 'danger', label: 'Rechazo definitivo' };
  return APPLICATION_STATUS[application.status];
}

export function decisionMessage(application: ReviewState): string {
  if (application.status === 'corrections') {
    return 'La solicitante debe corregir y reenviar desde la app.';
  }
  if (isFinalRejection(application)) {
    return 'Se agotaron las dos apelaciones. El plazo para una nueva solicitud es de 30 días desde esta decisión.';
  }
  if (application.status === 'rejected') {
    return application.appealsUsed === 0
      ? 'La solicitante puede presentar su primera apelación desde la app.'
      : 'La solicitante puede presentar su segunda y última apelación desde la app.';
  }
  return application.status === 'approved' ? 'Aprobada.' : '';
}
