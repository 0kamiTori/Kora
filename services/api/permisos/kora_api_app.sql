-- =============================================================================
-- kora_api_app.sql  -  Permisos mínimos del rol de ejecución de services/api
--
-- El rol kora_api_app es con el que la API del registro se conecta en un
-- entorno remoto. Lo crea quien administra la base, con contraseña generada
-- fuera del repositorio:
--
--   CREATE ROLE kora_api_app LOGIN PASSWORD '...' NOSUPERUSER NOCREATEDB
--       NOCREATEROLE NOREPLICATION NOBYPASSRLS;
--
-- Este script solo concede permisos y puede repetirse. El alta inserta filas y
-- nunca las modifica ni borra; la única actualización es marcar una invitación
-- como usada. El catálogo de consentimiento es de solo lectura (migración 0002)
-- y las invitaciones las carga quien migra, no la API.
-- Repetirlo después de cada migración que cree tablas.
-- =============================================================================

BEGIN;

REVOKE ALL ON ALL TABLES IN SCHEMA kora FROM kora_api_app;
GRANT USAGE ON SCHEMA kora TO kora_api_app;
GRANT SELECT, INSERT ON kora.accounts, kora.account_credentials, kora.account_roles,
    kora.account_consents, kora.registration_receipts TO kora_api_app;
GRANT SELECT ON kora.consent_versions TO kora_api_app;
GRANT SELECT, UPDATE ON kora.registration_invitations TO kora_api_app;
-- Sesiones: se crean al ingresar y solo se actualizan para cerrarlas; nunca se borran.
GRANT SELECT, INSERT, UPDATE ON kora.account_sessions TO kora_api_app;
-- Solicitudes de conductora: lee el texto de autorización (no lo escribe), crea y
-- corrige solicitudes, y añade eventos al historial; nunca borra.
GRANT SELECT ON kora.driver_authorization_versions TO kora_api_app;
GRANT SELECT, INSERT, UPDATE ON kora.driver_applications TO kora_api_app;
GRANT SELECT, INSERT ON kora.driver_application_events TO kora_api_app;
GRANT SELECT ON public.kora_alembic_version TO kora_api_app;
GRANT EXECUTE ON FUNCTION kora.require_approved_consent() TO kora_api_app;

COMMIT;
