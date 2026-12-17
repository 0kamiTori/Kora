import { useQuery } from '@tanstack/react-query';
import { useMemo, useState } from 'react';
import { useAuth } from '../../app/providers/AuthProvider';
import { DataTable, type Column } from '../../shared/ui/DataTable';
import { StatusBadge } from '../../shared/ui/StatusBadge';
import { formatDateTime } from '../../shared/utils/date.utils';
import { ApplicationReviewDrawer } from './ApplicationReviewDrawer';
import {
  APPLICATION_STATUS,
  applicationBadge,
  isAwaitingDecision,
  type ApplicationStatus,
  type DriverApplication,
} from './application.types';
import { listDriverApplications } from './applications.api';

type Filter = ApplicationStatus | 'all' | 'awaiting';

/** Solicitudes de conductora enviadas desde la app, leídas de la base compartida. */
export function DriverApplicationsPage() {
  const { hasPermission } = useAuth();
  const canReview = hasPermission('drivers:review');
  const [filter, setFilter] = useState<Filter>('awaiting');
  const [selected, setSelected] = useState<string | null>(null);
  const query = useQuery({ queryKey: ['driver-applications'], queryFn: listDriverApplications });

  const rows = useMemo(
    () =>
      query.data?.items.filter((item) =>
        filter === 'all'
          ? true
          : filter === 'awaiting'
            ? isAwaitingDecision(item.status)
            : item.status === filter,
      ),
    [query.data, filter],
  );

  const columns = useMemo<Column<DriverApplication>[]>(
    () => [
      {
        id: 'updatedAt',
        header: 'Último cambio',
        sortValue: (item) => item.updatedAt,
        cell: (item) => formatDateTime(item.updatedAt),
      },
      {
        id: 'legalName',
        header: 'Solicitante',
        sortValue: (item) => item.legalName,
        cell: (item) => item.legalName,
      },
      {
        id: 'document',
        header: 'Documento',
        cell: (item) => `${item.documentType} ${item.documentNumberMasked}`,
      },
      {
        id: 'vehicle',
        header: 'Automóvil',
        cell: (item) => `${item.vehicle.plate} · ${item.vehicle.brand} ${item.vehicle.model}`,
      },
      {
        id: 'status',
        header: 'Estado',
        sortValue: (item) => item.status,
        cell: (item) => <StatusBadge {...applicationBadge(item)} />,
      },
      {
        id: 'actions',
        header: 'Acciones',
        cell: (item) =>
          canReview ? (
            <button type="button" className="btn btn--small" onClick={() => setSelected(item.id)}>
              {isAwaitingDecision(item.status) ? 'Revisar' : 'Ver'}
              <span className="sr-only"> la solicitud de {item.legalName}</span>
            </button>
          ) : (
            <span className="muted">Solo verificación</span>
          ),
      },
    ],
    [canReview],
  );

  return (
    <section>
      <header className="page-header">
        <div>
          <h1>Solicitudes de conductora</h1>
          <p className="muted">
            Solicitudes enviadas desde la aplicación móvil con datos escritos: documento, licencia y
            automóvil. No incluyen fotografías ni biometría. Abrir una solicitud queda registrado en
            la bitácora.
          </p>
        </div>
      </header>

      {query.data?.connected === false ? (
        <p role="status" className="muted">
          La base de datos todavía no tiene las tablas de solicitudes de la app.
        </p>
      ) : (
        <>
          <div className="toolbar">
            <div className="field field--inline">
              <label htmlFor="application-filter">Estado</label>
              <select
                id="application-filter"
                value={filter}
                onChange={(event) => setFilter(event.target.value as Filter)}
              >
                <option value="awaiting">Por decidir</option>
                <option value="all">Todas</option>
                <option value="corrections">{APPLICATION_STATUS.corrections.label}</option>
                <option value="rejected">{APPLICATION_STATUS.rejected.label}</option>
                <option value="approved">{APPLICATION_STATUS.approved.label}</option>
              </select>
            </div>
          </div>

          <DataTable
            caption="Solicitudes de conductora enviadas desde la app"
            columns={columns}
            rows={rows}
            getRowId={(item) => item.id}
            isLoading={query.isLoading}
            error={query.error}
            onRetry={() => void query.refetch()}
            emptyMessage={
              filter === 'awaiting'
                ? 'No hay solicitudes por decidir.'
                : 'No hay solicitudes con ese estado.'
            }
            selectedRowId={selected}
          />
        </>
      )}

      <ApplicationReviewDrawer applicationId={selected} onClose={() => setSelected(null)} />
    </section>
  );
}
