import '../onboarding/registration_models.dart' show isUuid;

/// What the service tells the app about the signed-in account. It never
/// includes the e-mail, the phone, the birth date or the password.
class SessionAccount {
  const SessionAccount({
    required this.id,
    required this.name,
    required this.roles,
    required this.wantsToDrive,
  });
  final String id, name;
  final List<String> roles;
  final bool wantsToDrive;

  String get profileLabel => roles.contains('driver')
      ? 'Conductora'
      : wantsToDrive
      ? 'Pasajera · Quiere conducir'
      : 'Pasajera';

  factory SessionAccount.fromJson(Object? json) {
    if (json is! Map<String, dynamic>) {
      throw const FormatException('Invalid account');
    }
    final roles = json['roles'];
    final intent = json['onboarding_intent'];
    if (json['id'] is! String ||
        !isUuid(json['id'] as String) ||
        json['display_name'] is! String ||
        (json['display_name'] as String).trim().isEmpty ||
        (json['display_name'] as String).runes.length > 100 ||
        roles is! List ||
        roles.isEmpty ||
        roles.any((role) => role is! String) ||
        (intent != 'passenger' && intent != 'driver')) {
      throw const FormatException('Invalid account');
    }
    return SessionAccount(
      id: json['id'] as String,
      name: json['display_name'] as String,
      roles: List.unmodifiable(roles.cast<String>()),
      wantsToDrive: intent == 'driver',
    );
  }
}

class AuthSession {
  const AuthSession({
    required this.token,
    required this.expiresAt,
    required this.account,
  });
  final String token;
  final DateTime expiresAt;
  final SessionAccount account;

  static DateTime _expiry(Object? value) {
    final parsed = value is String ? DateTime.tryParse(value) : null;
    if (parsed == null) throw const FormatException('Invalid expiry');
    return parsed;
  }

  /// Answer of a sign-in: carries the new token.
  factory AuthSession.created(Map<String, dynamic> json) {
    final token = json['token'];
    if (token is! String || token.length < 32 || token.length > 128) {
      throw const FormatException('Invalid token');
    }
    return AuthSession(
      token: token,
      expiresAt: _expiry(json['expires_at']),
      account: SessionAccount.fromJson(json['account']),
    );
  }

  /// Answer of a session check: the token is the one already held.
  factory AuthSession.checked(String token, Map<String, dynamic> json) =>
      AuthSession(
        token: token,
        expiresAt: _expiry(json['expires_at']),
        account: SessionAccount.fromJson(json['account']),
      );
}

const sessionErrorMessages = {
  'REQUIRED_FIELDS_MISSING': '!OJO! faltan datos obligatorios',
  'INVALID_CREDENTIALS': 'Correo o contraseña incorrectos',
  'SESSION_INVALID': 'Tu sesión terminó. Ingresa de nuevo.',
  'REQUEST_INVALID': 'Revisa los datos de la solicitud',
  'BODY_TOO_LARGE': 'Revisa los datos de la solicitud',
  'UNSUPPORTED_MEDIA_TYPE': 'Revisa los datos de la solicitud',
  'RATE_LIMITED': 'Demasiados intentos. Inténtalo nuevamente más tarde.',
  'SESSIONS_UNAVAILABLE': SessionFailure.unavailable,
  'DATABASE_UNAVAILABLE': SessionFailure.unavailable,
  'INTERNAL_ERROR': SessionFailure.unavailable,
  'CONNECTION_ERROR': 'No pudimos conectar con el servicio. Comprueba la conexión e inténtalo de nuevo.',
  'RESPONSE_INVALID': 'No pudimos confirmar la respuesta del servicio.',
};

class SessionFailure implements Exception {
  const SessionFailure(this.code);
  static const unavailable =
      'No pudimos completar la solicitud. Inténtalo nuevamente más tarde.';
  final String code;

  /// The service refused the credentials or the token; retrying will not help.
  bool get rejected =>
      code == 'INVALID_CREDENTIALS' || code == 'SESSION_INVALID';
  String get message => sessionErrorMessages[code] ?? unavailable;
  // Never retain a Dio exception, a response payload, a token or credentials.
  @override
  String toString() => 'SessionFailure($code)';
}
