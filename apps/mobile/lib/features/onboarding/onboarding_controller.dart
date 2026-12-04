import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../driver/driver_controller.dart';
import 'onboarding_models.dart';

/// No administrative decision is stored on the phone: the review comes from
/// the service for the signed-in account, or is unavailable.
final driverReviewProvider = Provider<DriverReview>(
  (ref) =>
      ref.watch(driverControllerProvider).snapshot?.review ??
      const DriverReview(stage: ReviewStage.unavailable),
);

final registrationDateProvider = Provider<DateTime>((ref) => DateTime.now());

final onboardingControllerProvider = Provider<OnboardingController>(
  (ref) => const OnboardingController(),
);

class OnboardingController {
  const OnboardingController();
  String get connectionNotice =>
      'Ingresa con tu cuenta para enviar esta solicitud. '
      'No se ha guardado ni enviado información.';
}
