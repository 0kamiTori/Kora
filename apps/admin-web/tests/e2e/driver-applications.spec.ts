import { expect, test } from '@playwright/test';
import { USERS, login, mainNavigation } from './helpers';

/**
 * Solicitudes de conductora enviadas desde la app. Se prueba contra el adaptador
 * mock con datos ficticios; permisos, enmascarado y reglas reales los garantiza
 * el backend (services/admin-api/tests/test_solicitudes_conductora.py).
 */
test.describe('driver applications', () => {
  const table = 'Solicitudes de conductora enviadas desde la app';

  test('verification asks for corrections with a reason, and it is audited', async ({ page }) => {
    await login(page, USERS.verifier);
    await mainNavigation(page).getByRole('link', { name: 'Solicitudes de conductora' }).click();

    const row = page
      .getByRole('table', { name: table })
      .getByRole('row', { name: /Lucía Ejemplo/ });
    await expect(row).toContainText('CC ******5432');
    // La lista no muestra el número completo.
    await expect(row).not.toContainText('1098765432');
    await row.getByRole('button', { name: /Revisar/ }).click();

    const drawer = page.getByRole('dialog', { name: 'Solicitud de conductora' });
    await expect(drawer).toContainText('1098765432');
    await expect(drawer).toContainText('ABC123');

    // Sin motivo no se puede pedir correcciones.
    await drawer.getByRole('button', { name: 'Pedir correcciones' }).click();
    await expect(drawer.getByRole('alert')).toBeVisible();
    await drawer.getByRole('textbox').fill('La placa no coincide con el modelo indicado.');
    await drawer.getByRole('button', { name: 'Pedir correcciones' }).click();

    await expect(drawer).toContainText('En corrección');
    await expect(drawer).toContainText('Se pidieron correcciones');
    await expect(drawer.getByRole('button', { name: 'Aprobar' })).toHaveCount(0);
  });

  test('initial rejection offers an appeal without a waiting date', async ({ page }) => {
    await login(page, USERS.verifier);
    await mainNavigation(page).getByRole('link', { name: 'Solicitudes de conductora' }).click();
    const row = page
      .getByRole('table', { name: table })
      .getByRole('row', { name: /Lucía Ejemplo/ });
    await row.getByRole('button', { name: /Revisar/ }).click();
    const drawer = page.getByRole('dialog', { name: 'Solicitud de conductora' });
    await drawer.getByRole('textbox').fill('La licencia no corresponde a la categoría exigida.');
    await drawer.getByRole('button', { name: 'Rechazar' }).click();
    await expect(drawer).toContainText('puede presentar su primera apelación');
    await expect(drawer).not.toContainText('Puede volver a solicitar');
    await expect(drawer.getByRole('button', { name: 'Rechazar' })).toHaveCount(0);
  });

  test('operations sees the list but cannot open an application', async ({ page }) => {
    await login(page, USERS.operator);
    await mainNavigation(page).getByRole('link', { name: 'Solicitudes de conductora' }).click();
    const row = page
      .getByRole('table', { name: table })
      .getByRole('row', { name: /Lucía Ejemplo/ });
    await expect(row).toContainText('Solo verificación');
    await expect(row.getByRole('button')).toHaveCount(0);
  });

  test('audit has no access to applications', async ({ page }) => {
    await login(page, USERS.auditor);
    await expect(
      mainNavigation(page).getByRole('link', { name: 'Solicitudes de conductora' }),
    ).toHaveCount(0);
  });
});
