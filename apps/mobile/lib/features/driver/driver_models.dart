import '../onboarding/onboarding_models.dart';

class DriverAuthorization {
  const DriverAuthorization(this.version, this.text);
  final String version, text;
}

/// Everything the service reports about the driver application of the
/// signed-in account. The review state is owned by the server.
class DriverSnapshot {
  const DriverSnapshot({
    required this.review,
    this.authorization,
    this.application,
    this.documentTypes = const ['CC', 'CE', 'PPT'],
    this.licenseCategories = const ['B1', 'B2', 'B3', 'C1', 'C2', 'C3'],
  });
  final DriverReview review;
  final DriverAuthorization? authorization;

  /// Last values sent, to correct them when administration asks for it.
  final Map<String, String>? application;
  final List<String> documentTypes, licenseCategories;

  bool get available => authorization != null;
  bool get canSubmit => review.canSubmitNewApplication;

  static const _stages = {
    'draft': ReviewStage.draft,
    'pending': ReviewStage.pending,
    'corrections': ReviewStage.corrections,
    'rejected': ReviewStage.rejected,
    'appeal_pending': ReviewStage.appealPending,
    'approved': ReviewStage.approved,
  };

  factory DriverSnapshot.fromJson(Map<String, dynamic> json) {
    final review = json['review'];
    final authorization = json['authorization'];
    final application = json['application'];
    final limits = json['limits'];
    if (review is! Map<String, dynamic> ||
        !_stages.containsKey(review['stage']) ||
        review['appeals_used'] is! int ||
        (review['appeals_used'] as int) < 0 ||
        (review['appeals_used'] as int) > 2 ||
        review['can_submit'] is! bool ||
        review['can_appeal'] is! bool ||
        (review['reason'] != null && review['reason'] is! String) ||
        (authorization != null &&
            (authorization is! Map<String, dynamic> ||
                authorization['version'] is! String ||
                authorization['text'] is! String ||
                (authorization['text'] as String).trim().isEmpty)) ||
        (application != null && application is! Map<String, dynamic>)) {
      throw const FormatException('Invalid driver application');
    }
    final next = review['next_application_at'];
    final nextAt = next == null
        ? null
        : (next is String ? DateTime.tryParse(next) : null);
    if (next != null && nextAt == null) {
      throw const FormatException('Invalid driver application');
    }
    List<String>? list(String key) {
      final value = limits is Map<String, dynamic> ? limits[key] : null;
      return value is List &&
              value.isNotEmpty &&
              value.every((e) => e is String)
          ? List.unmodifiable(value.cast<String>())
          : null;
    }

    return DriverSnapshot(
      review: DriverReview(
        stage: _stages[review['stage']]!,
        appealsUsed: review['appeals_used'] as int,
        reason: review['reason'] as String?,
        nextApplicationAt: nextAt,
        canSubmitNewApplication: review['can_submit'] as bool,
        canAppeal: review['can_appeal'] as bool,
      ),
      authorization: authorization == null
          ? null
          : DriverAuthorization(
              (authorization as Map<String, dynamic>)['version'] as String,
              authorization['text'] as String,
            ),
      application: application == null
          ? null
          : {
              for (final entry in (application as Map<String, dynamic>).entries)
                if (entry.value is String || entry.value is int)
                  entry.key: '${entry.value}',
            },
      documentTypes: list('document_types') ?? const ['CC', 'CE', 'PPT'],
      licenseCategories:
          list('license_categories') ??
          const ['B1', 'B2', 'B3', 'C1', 'C2', 'C3'],
    );
  }
}

const driverErrorMessages = {
  'REQUIRED_FIELDS_MISSING': '!OJO! faltan datos obligatorios',
  'VALIDATION_ERROR': 'Revisa los datos de la solicitud',
  'AUTHORIZATION_REQUIRED':
      '!OJO! Confirma tu autorización para enviar la solicitud',
  'AUTHORIZATION_VERSION_CHANGED':
      'El texto de autorización cambió. Léelo de nuevo antes de enviar.',
  'APPLICATION_NOT_ALLOWED':
      'Tu solicitud no admite esta acción en su estado actual.',
  'APPLICATIONS_UNAVAILABLE':
      'Las solicitudes de conductora aún no están habilitadas.',
  'SESSION_INVALID': 'Tu sesión terminó. Ingresa de nuevo.',
  'REQUEST_INVALID': 'Revisa los datos de la solicitud',
  'BODY_TOO_LARGE': 'Revisa los datos de la solicitud',
  'UNSUPPORTED_MEDIA_TYPE': 'Revisa los datos de la solicitud',
  'RATE_LIMITED': 'Demasiados intentos. Inténtalo nuevamente más tarde.',
  'DATABASE_UNAVAILABLE': DriverFailure.unavailable,
  'CONNECTION_ERROR': 'No pudimos conectar con el servicio. Comprueba la conexión e inténtalo de nuevo.',
  'RESPONSE_INVALID': 'No pudimos confirmar la respuesta del servicio.',
};

class DriverFailure implements Exception {
  const DriverFailure(this.code, {this.fields = const {}});
  static const unavailable =
      'No pudimos completar la solicitud. Inténtalo nuevamente más tarde.';
  final String code;

  /// Field name → message supplied by the service.
  final Map<String, String> fields;
  bool get sessionEnded => code == 'SESSION_INVALID';
  String get message => driverErrorMessages[code] ?? unavailable;
  // Never retain a Dio exception, a response payload, a token or form values.
  @override
  String toString() => 'DriverFailure($code)';
}
