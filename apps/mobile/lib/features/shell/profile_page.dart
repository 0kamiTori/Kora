import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/theme/premium_theme.dart';
import '../session/session_controller.dart';

class ProfilePage extends ConsumerWidget {
  const ProfilePage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final session = ref.watch(sessionControllerProvider);
    final account = session.status == SessionStatus.signedIn
        ? session.account
        : null;
    final accent = Theme.of(context).colorScheme.primary;
    return Scaffold(
      appBar: AppBar(title: const Text('Tu espacio')),
      body: SafeArea(
        child: ListView(
          padding: const EdgeInsets.all(24),
          children: [
            const SizedBox(height: 12),
            Align(
              alignment: Alignment.centerLeft,
              child: Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: KoraColors.surface,
                  border: Border.all(
                    color: account == null ? KoraColors.border : accent,
                  ),
                ),
                child: Icon(
                  account == null ? Icons.person_outline : Icons.person,
                  color: accent,
                  size: 32,
                ),
              ),
            ),
            const SizedBox(height: 24),
            Text(
              account == null ? 'Köra, a tu estilo.' : 'Hola, ${account.name}.',
              key: const Key('profile-title'),
              style: Theme.of(context).textTheme.headlineLarge,
            ),
            const SizedBox(height: 12),
            Text(
              account == null
                  ? 'Los pequeños detalles también hacen tu experiencia.'
                  : account.profileLabel,
              key: const Key('profile-subtitle'),
              style: const TextStyle(color: KoraColors.muted),
            ),
            const SizedBox(height: 30),
            if (session.status == SessionStatus.restoring) ...[
              const LinearProgressIndicator(),
              const SizedBox(height: 12),
              const Text(
                'Comprobando tu sesión…',
                style: TextStyle(color: KoraColors.muted, fontSize: 12),
              ),
              const SizedBox(height: 18),
            ],
            if (session.status == SessionStatus.unconfirmed) ...[
              _entry(
                context,
                'No pudimos comprobar tu sesión',
                session.busy
                    ? 'Consultando el servicio…'
                    : 'Toca para intentarlo de nuevo',
                Icons.cloud_off_outlined,
                key: const Key('session-retry'),
                onTap: session.busy
                    ? null
                    : () => ref
                          .read(sessionControllerProvider.notifier)
                          .restore(),
                trailing: Icons.refresh,
              ),
              const SizedBox(height: 12),
            ],
            if (session.status == SessionStatus.signedOut) ...[
              _entry(
                context,
                'Ingresar',
                'Ya tengo una cuenta',
                Icons.login,
                key: const Key('login-entry'),
                onTap: () => context.push('/profile/login'),
              ),
              const SizedBox(height: 12),
              _entry(
                context,
                'Crear mi cuenta',
                'Pasajera o futura conductora',
                Icons.person_add_outlined,
                onTap: () => context.push('/profile/register'),
              ),
              const SizedBox(height: 12),
            ],
            _entry(
              context,
              'Ser conductora',
              'Requisitos y solicitud de habilitación',
              Icons.directions_car_outlined,
              onTap: () => context.push('/profile/driver/request'),
            ),
            const SizedBox(height: 12),
            _entry(
              context,
              'Mi solicitud',
              'Estado, observaciones y apelaciones',
              Icons.fact_check_outlined,
              onTap: () => context.push('/profile/driver/status'),
            ),
            const SizedBox(height: 24),
            _entry(
              context,
              'Apariencia',
              'Elige el color de tu aplicación',
              Icons.palette_outlined,
              key: const Key('appearance-entry'),
              onTap: () => context.push('/profile/appearance'),
            ),
            if (account != null ||
                session.status == SessionStatus.unconfirmed) ...[
              const SizedBox(height: 24),
              OutlinedButton.icon(
                key: const Key('logout'),
                onPressed: session.busy
                    ? null
                    : () => ref
                          .read(sessionControllerProvider.notifier)
                          .signOut(),
                icon: const Icon(Icons.logout),
                label: Text(
                  session.busy ? 'Cerrando sesión…' : 'Cerrar sesión',
                ),
                style: OutlinedButton.styleFrom(
                  foregroundColor: KoraColors.danger,
                  side: const BorderSide(color: KoraColors.border),
                  padding: const EdgeInsets.symmetric(vertical: 16),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(20),
                  ),
                ),
              ),
            ],
            const SizedBox(height: 30),
            Text(
              account == null
                  ? 'El registro es por invitación durante el piloto. Las solicitudes de conductora siguen en preparación.'
                  : 'Tu sesión queda guardada en este teléfono hasta que la cierres. Las solicitudes de conductora siguen en preparación.',
              style: const TextStyle(
                color: KoraColors.muted,
                fontSize: 12,
                height: 1.7,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _entry(
    BuildContext context,
    String title,
    String subtitle,
    IconData icon, {
    Key? key,
    VoidCallback? onTap,
    IconData trailing = Icons.chevron_right,
  }) => ListTile(
    key: key,
    contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
    shape: RoundedRectangleBorder(
      borderRadius: BorderRadius.circular(20),
      side: const BorderSide(color: KoraColors.border),
    ),
    tileColor: KoraColors.surface,
    leading: Icon(icon, color: Theme.of(context).colorScheme.primary),
    title: Text(title),
    subtitle: Text(subtitle),
    trailing: Icon(trailing),
    onTap: onTap,
  );
}
