import 'package:material_ui/material_ui.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../core/theme/premium_theme.dart';
import '../driver/driver_controller.dart';
import 'onboarding_controller.dart';
import 'onboarding_models.dart';
import 'onboarding_widgets.dart';

export '../driver/driver_request_page.dart';

class DriverStatusPage extends ConsumerWidget {
  const DriverStatusPage({super.key});
  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final review = ref.watch(driverReviewProvider);
    final driver = ref.watch(driverControllerProvider);
    final color = switch (review.stage) {
      ReviewStage.rejected => KoraColors.danger,
      ReviewStage.approved => KoraColors.success,
      _ => KoraColors.pending,
    };
    return OnboardingLayout(
      eyebrow: 'Tu proceso',
      title: 'Cada paso,\ncon claridad.',
      description: 'Consulta las observaciones de administración y las opciones de tu solicitud.',
      children: [
        OnboardingCard(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(
                review.stage == ReviewStage.unavailable
                    ? Icons.cloud_off_outlined
                    : Icons.fact_check_outlined,
                color: color,
                size: 32,
              ),
              const SizedBox(height: 18),
              Text(review.title, style: Theme.of(context).textTheme.titleLarge),
              const SizedBox(height: 12),
              Text(switch (review.stage) {
                ReviewStage.unavailable =>
                  driver.signedIn
                      ? (driver.failure?.message ??
                            'Consultando el estado de tu solicitud…')
                      : 'Ingresa con tu cuenta para consultar el estado de tu solicitud.',
                ReviewStage.draft =>
                  'Aún no has enviado una solicitud de conductora.',
                ReviewStage.pending =>
                  'Tu solicitud está pendiente de una decisión administrativa.',
                ReviewStage.corrections => 'Revisa las observaciones y corrige lo solicitado antes de reenviar.',
                ReviewStage.rejected =>
                  review.isFinalRejection
                      ? 'Administración rechazó tu segunda apelación. Ya no puedes apelar esta solicitud.'
                      : 'Puedes consultar el motivo y las oportunidades de revisión disponibles.',
                ReviewStage.appealPending =>
                  'Administración está revisando tu apelación ${review.appealsUsed} de 2. Te informaremos aquí de la decisión.',
                ReviewStage.approved => 'Este estado corresponde a la revisión administrativa. No acredita biometría verificada ni permite viajes en esta entrega.',
              }, style: const TextStyle(color: KoraColors.muted)),
              if (review.reason case final reason?) ...[
                const SizedBox(height: 20),
                const Divider(),
                const SizedBox(height: 10),
                const Text(
                  'Motivo de administración',
                  style: TextStyle(fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 8),
                Text(reason),
              ],
            ],
          ),
        ),
        if (review.stage != ReviewStage.unavailable)
          OnboardingCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Apelaciones utilizadas',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                const SizedBox(height: 10),
                Text(
                  '${review.appealsUsed} de 2',
                  style: Theme.of(context).textTheme.headlineMedium,
                ),
                const SizedBox(height: 8),
                const Text(
                  'Una sola apelación pendiente a la vez. Cada solicitud de revisión necesita un motivo.',
                  style: TextStyle(color: KoraColors.muted),
                ),
              ],
            ),
          ),
        if (review.isFinalRejection)
          OnboardingCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  review.canSubmitNewApplication
                      ? 'Ya puedes presentar una nueva solicitud'
                      : 'Cuándo puedes volver a solicitarlo',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                const SizedBox(height: 10),
                Text(
                  review.nextApplicationAt == null
                      ? 'La fecha se confirmará con el servicio.'
                      : 'A partir del ${_date(review.nextApplicationAt!)}',
                ),
                const SizedBox(height: 8),
                const Text(
                  'El plazo de 30 días cuenta desde el rechazo definitivo. Conservas tu cuenta de pasajera.',
                  style: TextStyle(color: KoraColors.muted),
                ),
              ],
            ),
          ),
        if (review.allowsAppeal)
          FilledButton(
            key: const Key('status-appeal'),
            onPressed: () => context.push('/profile/driver/appeal'),
            child: Text('Presentar apelación ${review.appealsUsed + 1} de 2'),
          ),
        if (review.canSubmitNewApplication)
          FilledButton(
            key: const Key('status-request'),
            onPressed: () => context.push('/profile/driver/request'),
            child: Text(switch (review.stage) {
              ReviewStage.corrections => 'Corregir y reenviar',
              ReviewStage.rejected => 'Preparar nueva solicitud',
              _ => 'Completar mi solicitud',
            }),
          ),
        if (!driver.signedIn && review.stage == ReviewStage.unavailable)
          FilledButton(
            key: const Key('status-login'),
            onPressed: () => context.push('/profile/login'),
            child: const Text('Ingresar'),
          ),
        if (driver.signedIn) ...[
          const SizedBox(height: 12),
          OutlinedButton.icon(
            key: const Key('status-refresh'),
            onPressed: driver.loading || driver.sending
                ? null
                : () => ref.read(driverControllerProvider.notifier).refresh(),
            icon: const Icon(Icons.refresh),
            label: Text(driver.loading ? 'Actualizando…' : 'Actualizar estado'),
          ),
        ],
        const SizedBox(height: 12),
        OutlinedButton(
          onPressed: () => context.push('/profile/driver/appeal'),
          child: const Text('Consultar apelaciones'),
        ),
        const SizedBox(height: 18),
        const OnboardingNotice(
          text: 'El estado, los intentos y la fecha de nueva solicitud deben ser confirmados por el servicio. Cambiar la fecha del teléfono no habilita una solicitud.',
        ),
      ],
    );
  }
}

String _date(DateTime instant) {
  // Colombia is UTC−5, without daylight saving. Server timestamps are UTC.
  final date = instant.toUtc().subtract(const Duration(hours: 5));
  return '${date.day.toString().padLeft(2, '0')}/${date.month.toString().padLeft(2, '0')}/${date.year} '
      'a las ${date.hour.toString().padLeft(2, '0')}:${date.minute.toString().padLeft(2, '0')} (Colombia)';
}

class DriverAppealPage extends ConsumerStatefulWidget {
  const DriverAppealPage({super.key});
  @override
  ConsumerState<DriverAppealPage> createState() => _DriverAppealPageState();
}

class _DriverAppealPageState extends ConsumerState<DriverAppealPage> {
  final _reason = TextEditingController();
  bool _attempted = false;
  @override
  void dispose() {
    _reason.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final review = ref.watch(driverReviewProvider);
    final driver = ref.watch(driverControllerProvider);
    final eligible = review.allowsAppeal && !driver.sending;
    return OnboardingLayout(
      eyebrow: 'Tu voz cuenta',
      title: 'Solicita una\nnueva revisión.',
      description: 'Explica qué consideras incorrecto en la decisión. Administración revisará tu motivo y dará una respuesta.',
      children: [
        OnboardingCard(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                review.stage == ReviewStage.unavailable
                    ? 'Estado por consultar'
                    : '${review.appealsUsed} de 2 oportunidades utilizadas',
                style: Theme.of(context).textTheme.titleMedium,
              ),
              const SizedBox(height: 10),
              Text(
                eligible
                    ? 'Puedes presentar la apelación ${review.appealsUsed + 1} de 2.'
                    : review.stage == ReviewStage.appealPending
                    ? 'Ya hay una apelación pendiente. Espera su resolución.'
                    : review.isFinalRejection
                    ? 'Has utilizado las dos oportunidades. Consulta cuándo puedes iniciar una nueva solicitud.'
                    : review.stage == ReviewStage.approved
                    ? 'Tu solicitud ya fue aprobada.'
                    : 'Necesitas una solicitud rechazada y disponibilidad confirmada para apelar.',
                style: const TextStyle(color: KoraColors.muted),
              ),
              if (review.reason case final reason?) ...[
                const SizedBox(height: 18),
                const Text(
                  'Motivo de la decisión',
                  style: TextStyle(fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 8),
                Text(reason),
              ],
            ],
          ),
        ),
        TextField(
          key: const Key('appeal-reason'),
          controller: _reason,
          enabled: eligible,
          minLines: 5,
          maxLines: 10,
          decoration:
              onboardingInput(
                'Motivo de tu apelación',
                hint: 'Describe qué debe revisarse',
              ).copyWith(
                errorText: !_attempted
                    ? null
                    : _reason.text.trim().isEmpty
                    ? 'Escribe el motivo de tu apelación'
                    : _reason.text.trim().length < 20
                    ? 'Explica el motivo con al menos 20 caracteres'
                    : driver.failure?.fields['reason'],
              ),
        ),
        const SizedBox(height: 20),
        if (driver.failure != null && driver.failure!.fields.isEmpty)
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: Text(
              driver.failure!.message,
              key: const Key('appeal-error'),
              style: const TextStyle(color: KoraColors.danger),
            ),
          ),
        const OnboardingNotice(
          text: 'Explica tu motivo en 20 a 500 caracteres. Si pierdes la conexión, actualiza el estado antes de volver a enviar la apelación.',
        ),
        FilledButton(
          key: const Key('appeal-submit'),
          onPressed: eligible
              ? () async {
                  setState(() => _attempted = true);
                  if (_reason.text.trim().length < 20) return;
                  if (!driver.signedIn) {
                    // Review supplied without a session: nothing can be sent.
                    showConnectionNotice(
                      context,
                      ref.read(onboardingControllerProvider).connectionNotice,
                    );
                    return;
                  }
                  final sent = await ref
                      .read(driverControllerProvider.notifier)
                      .appeal(_reason.text.trim());
                  if (sent && context.mounted) {
                    context.pushReplacement('/profile/driver/status');
                  }
                }
              : null,
          child: Text(driver.sending ? 'Enviando…' : 'Enviar apelación'),
        ),
        const SizedBox(height: 12),
        TextButton(
          onPressed: () => context.push('/profile/driver/status'),
          child: const Text('Ver estado de mi solicitud'),
        ),
      ],
    );
  }
}
