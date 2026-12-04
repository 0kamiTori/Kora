-- =============================================================================
-- kora_portal_app.sql  -  Permisos mínimos del rol de ejecución del portal
--
-- El rol kora_portal_app es con el que services/admin-api se conecta en un
-- entorno remoto. Lo crea quien administra la base, con contraseña generada
-- fuera del repositorio:
--
--   CREATE ROLE kora_portal_app LOGIN PASSWORD '...' NOSUPERUSER NOCREATEDB
--       NOCREATEROLE NOREPLICATION NOBYPASSRLS;
--
-- Este script solo concede permisos y puede repetirse. Requiere que exista
-- kora_portal_lectura (kora_lectura.sql). Con este rol el portal:
--   - lee sus tablas y las cuentas de la app (solo kora.accounts y account_roles);
--   - inserta y actualiza sus tablas operativas; no borra filas en ninguna;
--   - solo añade a la bitácora (audit_log) y a los historiales;
--   - no crea ni modifica personas administradoras ni el esquema.
-- `init-db`, `create-admin` y `retire-pilot` se ejecutan con el rol propietario.
-- No lo ejecuta `init-db`. Repetirlo después de cada script que cree tablas.
-- =============================================================================

BEGIN;

REVOKE ALL ON ALL TABLES IN SCHEMA public FROM kora_portal_app;
GRANT kora_portal_lectura TO kora_portal_app;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO kora_portal_app;
GRANT INSERT, UPDATE ON
    accounts, alerts, auth_sessions, consent_records, driver_documents, drivers,
    parameters, privacy_requests, reference_routes, share_links, trips, vehicles,
    verifications, biometric_references
    TO kora_portal_app;
GRANT INSERT ON
    audit_log, alert_deliveries, anomaly_assessments, anomaly_factors,
    parameter_versions, positions, privacy_request_events, route_changes,
    trip_status_changes
    TO kora_portal_app;

-- Solicitudes de conductora (esquema kora de la API compartida). El portal las
-- lee, solo cambia las columnas de la decisión y añade eventos al historial. No
-- crea ni borra solicitudes y no puede cambiar los datos que envió la persona.
-- Se omite si la base todavía no tiene esas tablas.
DO $$
BEGIN
    IF to_regclass('kora.driver_applications') IS NOT NULL THEN
        GRANT SELECT ON kora.driver_applications, kora.driver_application_events
            TO kora_portal_app;
        GRANT UPDATE (status, decided_at, decided_by, decision_reason,
                      next_application_at, updated_at)
            ON kora.driver_applications TO kora_portal_app;
        GRANT INSERT ON kora.driver_application_events TO kora_portal_app;
    END IF;
END
$$;

COMMIT;
