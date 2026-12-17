import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useEffect, useId, useState } from 'react';
import { errorMessage } from '../../shared/api/client';
import { Modal } from '../../shared/ui/Modal';
import { ErrorState, LoadingState } from '../../shared/ui/PageState';
import { StatusBadge } from '../../shared/ui/StatusBadge';
import { formatDate, formatDateTime } from '../../shared/utils/date.utils';
import { REASON_MIN_LENGTH, validateReason } from '../../shared/utils/validators';
import {
  APPLICATION_EVENT_LABELS,
  DOCUMENT_TYPE_LABELS,
  MAX_APPEALS,
  applicationBadge,
  decisionMessage,
  isAwaitingDecision,
  isFinalRejection,
  type ApplicationDecision,
} from './application.types';
import { decideDriverApplication, getDriverApplication } from './applications.api';

interface ApplicationReviewDrawerProps {
  applicationId: string | null;
  onClose: () => void;
}

const REASON_MAX_LENGTH = 500;

/** Detalle de una solicitud y decisión. Abrirlo queda registrado en la bitácora. */
export function ApplicationReviewDrawer({ applicationId, onClose }: ApplicationReviewDrawerProps) {
  const queryClient = useQueryClient();
  const [reason, setReason] = useState('');
  const [validationError, setValidationError] = useState<string | null>(null);
  const reasonId = useId();
  const errorId = useId();

  const detail = useQuery({
    queryKey: ['driver-application', applicationId],
    queryFn: () => getDriverApplication(applicationId as string),
    enabled: applicationId !== null,
    // Cada consulta se audita: no se repite sola al volver a la pestaña.
    refetchOnWindowFocus: false,
    // Una apelación conserva el ID. Al reabrir se necesita la decisión vigente.
    gcTime: 0,
  });

  const decision = useMutation({
    mutationFn: (input: { decision: ApplicationDecision; reason?: string }) =>
      decideDriverApplication(applicationId as string, input.decision, input.reason),
    onSuccess: (updated) => {
      queryClient.setQueryData(['driver-application', applicationId], updated);
      void queryClient.invalidateQueries({ queryKey: ['driver-applications'] });
      setReason('');
    },
  });
  const { reset } = decision;

  useEffect(() => {
    setReason('');
    setValidationError(null);
    reset();
  }, [applicationId, reset]);

  const decide = (kind: ApplicationDecision) => {
    if (kind === 'approve') {
      setValidationError(null);
      decision.mutate({ decision: kind });
      return;
    }
    const problem =
      validateReason(reason, 'el motivo') ??
      (reason.trim().length > REASON_MAX_LENGTH
        ? `El motivo admite hasta ${REASON_MAX_LENGTH} caracteres.`
        : null);
    setValidationError(problem);
    if (!problem) decision.mutate({ decision: kind, reason: reason.trim() });
  };

  const application = detail.data;
  const shownError = validationError ?? (decision.error ? errorMessage(decision.error) : null);

  return (
    <Modal
      open={applicationId !== null}
      title="Solicitud de conductora"
      onClose={onClose}
      variant="drawer"
    >
      {detail.error ? (
        <ErrorState error={detail.error} onRetry={() => void detail.refetch()} />
      ) : !application ? (
        <LoadingState />
      ) : (
        <>
          <p>
            <StatusBadge {...applicationBadge(application)} />
          </p>
          <dl className="kv">
            <dt>Nombre en la app</dt>
            <dd>{application.displayName}</dd>
            <dt>Nombre legal</dt>
            <dd>{application.legalName}</dd>
            <dt>Documento</dt>
            <dd>
              {DOCUMENT_TYPE_LABELS[application.documentType] ?? application.documentType}{' '}
              {application.documentNumber}
            </dd>
            <dt>Licencia</dt>
            <dd>
              {application.licenseNumber} · categoría {application.licenseCategory} · vence el{' '}
              {formatDate(application.licenseExpiresOn)}
            </dd>
            <dt>Automóvil</dt>
            <dd>
              {application.vehicle.plate} · {application.vehicle.brand} {application.vehicle.model}{' '}
              {application.vehicle.year} · {application.vehicle.color}
            </dd>
            <dt>Enviada</dt>
            <dd>{formatDateTime(application.submittedAt)}</dd>
            <dt>Autorización</dt>
            <dd>
              {application.authorizationVersion}, aceptada el{' '}
              {formatDateTime(application.authorizedAt)}
            </dd>
            <dt>Apelaciones usadas</dt>
            <dd>
              {application.appealsUsed} de {MAX_APPEALS}
            </dd>
            {isFinalRejection(application) && application.nextApplicationAt && (
              <>
                <dt>Puede volver a solicitar</dt>
                <dd>{formatDateTime(application.nextApplicationAt)}</dd>
              </>
            )}
          </dl>

          <h3>Historial</h3>
          <ol className="timeline">
            {application.events.map((event) => (
              <li key={event.id}>
                <strong>{APPLICATION_EVENT_LABELS[event.kind]}</strong>
                <span className="muted">
                  {' '}
                  · {event.actor} · {formatDateTime(event.createdAt)}
                </span>
                {event.note && <p>{event.note}</p>}
              </li>
            ))}
          </ol>

          {isAwaitingDecision(application.status) ? (
            <form onSubmit={(event) => event.preventDefault()} noValidate>
              <h3>Decisión</h3>
              {application.status === 'appeal_pending' && application.appealsUsed === MAX_APPEALS && (
                <p>
                  Esta es la última apelación. Si la rechazas, la decisión será definitiva y la
                  solicitante deberá esperar 30 días para presentar una nueva solicitud.
                </p>
              )}
              <p className="muted">
                Aprobar no habilita viajes ni cambia la cuenta: registra que los datos escritos
                fueron revisados. No hay documentos ni biometría en esta entrega.
              </p>
              <div className="field">
                <label htmlFor={reasonId}>
                  Motivo (obligatorio para pedir correcciones o rechazar, mínimo {REASON_MIN_LENGTH}{' '}
                  caracteres). La solicitante lo verá en la app.
                </label>
                <textarea
                  id={reasonId}
                  rows={4}
                  value={reason}
                  onChange={(event) => setReason(event.target.value)}
                  aria-invalid={shownError ? true : undefined}
                  aria-describedby={shownError ? errorId : undefined}
                />
                {shownError && (
                  <p id={errorId} className="field__error" role="alert">
                    {shownError}
                  </p>
                )}
              </div>
              <div className="actions actions--end">
                <button
                  type="button"
                  className="btn btn--danger"
                  disabled={decision.isPending}
                  onClick={() => decide('reject')}
                >
                  Rechazar
                </button>
                {application.status === 'pending' && (
                  <button
                    type="button"
                    className="btn"
                    disabled={decision.isPending}
                    onClick={() => decide('corrections')}
                  >
                    Pedir correcciones
                  </button>
                )}
                <button
                  type="button"
                  className="btn btn--primary"
                  disabled={decision.isPending}
                  onClick={() => decide('approve')}
                >
                  {decision.isPending ? 'Guardando…' : 'Aprobar'}
                </button>
              </div>
            </form>
          ) : (
            <p role="status" className="muted">
              {decisionMessage(application)}
              {application.decidedBy && application.decidedAt
                ? ` Decisión de ${application.decidedBy}, ${formatDateTime(application.decidedAt)}.`
                : ''}
            </p>
          )}
        </>
      )}
    </Modal>
  );
}
