import { useQuery } from '@tanstack/react-query';
import { useMemo, useState } from 'react';
import { DataTable, type Column } from '../../shared/ui/DataTable';
import { formatDateTime } from '../../shared/utils/date.utils';
import { INTENT_LABELS, type AccountIntent, type AppAccount } from './account.types';
import { listAppAccounts } from './accounts.api';

const hidden = <span className="muted">No visible para tu rol</span>;

const COLUMNS: Column<AppAccount>[] = [
  {
    id: 'createdAt',
    header: 'Registro',
    sortValue: (account) => account.createdAt,
    cell: (account) => formatDateTime(account.createdAt),
  },
  {
    id: 'displayName',
    header: 'Nombre',
    sortValue: (account) => account.displayName,
    cell: (account) => account.displayName,
  },
  {
    id: 'intent',
    header: 'Perfil indicado',
    sortValue: (account) => account.intent,
    cell: (account) => INTENT_LABELS[account.intent],
  },
  { id: 'email', header: 'Correo', cell: (account) => account.emailMasked ?? hidden },
  { id: 'phone', header: 'Celular', cell: (account) => account.phoneMasked ?? hidden },
];

/** Cuentas creadas desde la app móvil, leídas de la base compartida. Solo lectura. */
export function AppAccountsPage() {
  const [intent, setIntent] = useState<AccountIntent | 'all'>('all');
  const [search, setSearch] = useState('');
  const query = useQuery({ queryKey: ['app-accounts'], queryFn: listAppAccounts });

  const rows = useMemo(() => {
    const term = search.trim().toLowerCase();
    return query.data?.items.filter(
      (account) =>
        (intent === 'all' || account.intent === intent) &&
        (term === '' || account.displayName.toLowerCase().includes(term)),
    );
  }, [query.data, intent, search]);

  const notConnected = query.data?.connected === false;
  const driversOnly = query.data?.scope === 'drivers_only';

  return (
    <section>
      <header className="page-header">
        <div>
          <h1>Cuentas de la app</h1>
          <p className="muted">
            Personas que crearon su cuenta desde la aplicación móvil. Es de solo lectura; el correo
            y el celular se muestran enmascarados.
            {driversOnly ? ' Tu rol ve únicamente a quienes indicaron que quieren conducir.' : ''}
          </p>
        </div>
      </header>

      {notConnected ? (
        <p role="status" className="muted">
          La base de datos todavía no tiene las tablas de cuentas de la app. Aparecerán aquí cuando
          la API de la app use esta misma base.
        </p>
      ) : (
        <>
          <div className="toolbar">
            {!driversOnly && (
              <div className="field field--inline">
                <label htmlFor="account-intent">Perfil indicado</label>
                <select
                  id="account-intent"
                  value={intent}
                  onChange={(event) => setIntent(event.target.value as AccountIntent | 'all')}
                >
                  <option value="all">Todos</option>
                  <option value="passenger">{INTENT_LABELS.passenger}</option>
                  <option value="driver">{INTENT_LABELS.driver}</option>
                </select>
              </div>
            )}
            <div className="field field--inline">
              <label htmlFor="account-search">Buscar por nombre</label>
              <input
                id="account-search"
                type="search"
                value={search}
                onChange={(event) => setSearch(event.target.value)}
              />
            </div>
          </div>

          <DataTable
            caption="Cuentas creadas desde la app"
            columns={COLUMNS}
            rows={rows}
            getRowId={(account) => account.id}
            isLoading={query.isLoading}
            error={query.error}
            onRetry={() => void query.refetch()}
            emptyMessage="Todavía no hay cuentas registradas desde la app."
          />
        </>
      )}
    </section>
  );
}
