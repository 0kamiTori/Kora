import { expect, test } from '@playwright/test';
import { USERS, login, mainNavigation } from './helpers';

/**
 * WEB01: las cuentas creadas desde la app se ven en el portal según el rol.
 * Se prueba contra el adaptador mock, con cuentas ficticias; el filtrado y el
 * enmascarado reales los garantiza el backend (services/admin-api/tests).
 */
test.describe('app accounts', () => {
  const table = 'Cuentas creadas desde la app';

  test('general administration sees every account with masked contact, and it is audited', async ({
    page,
  }) => {
    await login(page, USERS.admin);
    await mainNavigation(page).getByRole('link', { name: 'Cuentas de la app' }).click();

    const accounts = page.getByRole('table', { name: table });
    await expect(accounts.getByRole('row', { name: /María Prueba/ })).toContainText(
      're***@kora.example.invalid',
    );
    await expect(accounts.getByRole('row', { name: /Lucía Ejemplo/ })).toContainText(
      '+57 *** 0101',
    );
    // Ningún contacto completo llega a la pantalla.
    await expect(accounts).not.toContainText(/registro0\d@/);

    // La consulta queda en la bitácora (navegación interna: recargar reinicia el mock).
    await mainNavigation(page).getByRole('link', { name: 'Auditoría' }).click();
    await expect(
      page.getByRole('cell', { name: 'Consulta de cuentas de la app' }).first(),
    ).toBeVisible();
  });

  test('verification only sees people who want to drive', async ({ page }) => {
    await login(page, USERS.verifier);
    await mainNavigation(page).getByRole('link', { name: 'Cuentas de la app' }).click();

    const accounts = page.getByRole('table', { name: table });
    await expect(accounts.getByRole('row', { name: /Lucía Ejemplo/ })).toBeVisible();
    await expect(accounts.getByRole('row', { name: /María Prueba/ })).toHaveCount(0);
    await expect(page.getByText('Tu rol ve únicamente a quienes indicaron')).toBeVisible();
  });

  test('operations sees every account without contact data', async ({ page }) => {
    await login(page, USERS.operator);
    await mainNavigation(page).getByRole('link', { name: 'Cuentas de la app' }).click();

    const accounts = page.getByRole('table', { name: table });
    await expect(accounts.getByRole('row', { name: /María Prueba/ })).toBeVisible();
    await expect(accounts.getByRole('row', { name: /Lucía Ejemplo/ })).toBeVisible();
    await expect(accounts).not.toContainText('kora.example.invalid');
    await expect(accounts).not.toContainText('+57');
  });

  test('audit has no access to app accounts', async ({ page }) => {
    await login(page, USERS.auditor);
    await expect(mainNavigation(page).getByRole('link', { name: 'Cuentas de la app' })).toHaveCount(
      0,
    );
    await page.goto('/accounts');
    await expect(page).toHaveURL(/\/forbidden$/);
  });
});
