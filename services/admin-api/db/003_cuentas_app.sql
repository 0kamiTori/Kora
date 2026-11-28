-- =============================================================================
-- 003_cuentas_app.sql  -  Permiso para consultar las cuentas creadas en la app
--
-- Las cuentas de la app móvil las crea la API compartida (services/api) en el
-- esquema "kora" de esta misma base. El portal solo las lee. Este script añade
-- el permiso accounts:view y lo asigna a los roles que lo necesitan:
--   super_admin  todas las cuentas, contacto enmascarado
--   verifier     solo quienes indicaron que quieren conducir, contacto enmascarado
--   operator     todas las cuentas, sin datos de contacto
--   auditor      sin acceso (no necesita datos personales de cuentas)
-- SUPUESTO: reparto propuesto, pendiente de confirmar con el SRS.
-- =============================================================================

BEGIN;

ALTER TABLE role_permissions DROP CONSTRAINT role_permissions_known;
ALTER TABLE role_permissions ADD CONSTRAINT role_permissions_known CHECK (permission IN (
    'dashboard:view', 'drivers:view', 'drivers:review', 'drivers:sensitive',
    'trips:monitor', 'trips:history', 'alerts:view', 'alerts:attend',
    'audit:view', 'parameters:view', 'parameters:edit', 'privacy:manage',
    'accounts:view'
));

INSERT INTO role_permissions (role, permission) VALUES
    ('super_admin', 'accounts:view'),
    ('verifier', 'accounts:view'),
    ('operator', 'accounts:view');

COMMIT;
