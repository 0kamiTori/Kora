-- =============================================================================
-- 005_solicitudes_conductora.sql  -  Bitácora de las solicitudes de conductora
--
-- Las solicitudes las crea la app mediante la API compartida (esquema kora,
-- tablas driver_applications y driver_application_events). El portal las lee y
-- registra la decisión. Cada consulta del detalle y cada decisión quedan en
-- audit_log; no se guarda ningún dato de la solicitud en la bitácora, salvo el
-- motivo que escribe quien decide.
-- =============================================================================

BEGIN;

ALTER TABLE audit_log DROP CONSTRAINT audit_action_known;
ALTER TABLE audit_log ADD CONSTRAINT audit_action_known CHECK (action IN (
    'auth.login', 'driver.approved', 'driver.rejected',
    'sensitive.photo_viewed', 'sensitive.template_viewed', 'trip.history_viewed',
    'alert.acknowledged', 'alert.resolved', 'parameter.updated', 'privacy.status_changed',
    'accounts.viewed',
    'driver_application.viewed', 'driver_application.approved',
    'driver_application.corrections_requested', 'driver_application.rejected'
));

COMMIT;
