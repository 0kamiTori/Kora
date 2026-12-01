-- =============================================================================
-- 004_auditoria_cuentas_app.sql  -  Bitácora de consultas a las cuentas de la app
--
-- La pantalla "Cuentas de la app" muestra datos personales de quienes se
-- registraron. Cada consulta queda en audit_log con la acción accounts.viewed:
-- quién consultó, cuándo, con qué alcance y cuántas cuentas recibió. No se
-- guarda ningún dato de las cuentas.
-- =============================================================================

BEGIN;

ALTER TABLE audit_log DROP CONSTRAINT audit_action_known;
ALTER TABLE audit_log ADD CONSTRAINT audit_action_known CHECK (action IN (
    'auth.login', 'driver.approved', 'driver.rejected',
    'sensitive.photo_viewed', 'sensitive.template_viewed', 'trip.history_viewed',
    'alert.acknowledged', 'alert.resolved', 'parameter.updated', 'privacy.status_changed',
    'accounts.viewed'
));

COMMIT;
