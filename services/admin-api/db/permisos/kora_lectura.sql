-- =============================================================================
-- kora_lectura.sql  -  Permiso mínimo del portal sobre el esquema de la app
--
-- El portal solo lee dos tablas de la API compartida: kora.accounts y
-- kora.account_roles. Este script crea el rol de grupo kora_portal_lectura con
-- exactamente ese permiso. No puede iniciar sesión ni tiene contraseña: se le
-- concede al rol con el que se conecta services/admin-api.
--
--   GRANT kora_portal_lectura TO <rol_de_conexion_del_portal>;
--
-- No lo ejecuta `init-db` (requiere que el esquema kora ya exista, es decir,
-- que services/api haya aplicado sus migraciones). Lo aplica quien administra
-- la base. Puede repetirse sin efecto.
-- =============================================================================

BEGIN;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kora_portal_lectura') THEN
        CREATE ROLE kora_portal_lectura NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE
            NOREPLICATION NOBYPASSRLS;
    END IF;
END
$$;

GRANT USAGE ON SCHEMA kora TO kora_portal_lectura;
GRANT SELECT ON kora.accounts, kora.account_roles TO kora_portal_lectura;

COMMIT;
