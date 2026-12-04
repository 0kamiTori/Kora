import 'package:dio/dio.dart';

import '../../core/network/api_config.dart';
import 'session_models.dart';

abstract interface class SessionRepository {
  Future<AuthSession> signIn(String email, String password);
  Future<AuthSession> check(String token);
  Future<void> signOut(String token);
  void close();
}

class HttpSessionRepository implements SessionRepository {
  HttpSessionRepository(this.config, {Dio? dio})
    : _dio =
          dio ??
          Dio(
            BaseOptions(
              // The hosted service can take close to a minute to answer the
              // first request after an idle period.
              connectTimeout: const Duration(seconds: 20),
              sendTimeout: const Duration(seconds: 10),
              receiveTimeout: const Duration(seconds: 70),
              followRedirects: false,
              validateStatus: (_) => true,
              responseType: ResponseType.json,
              headers: {'Accept': 'application/json'},
            ),
          );
  final ApiConfig config;
  final Dio _dio;

  Future<Map<String, dynamic>?> _send(
    String method,
    String path,
    int success, {
    Map<String, String>? body,
    String? token,
  }) async {
    final base = config.uri;
    if (base == null) throw const SessionFailure('SESSIONS_UNAVAILABLE');
    try {
      final response = await _dio.request<Object?>(
        base.replace(path: '${base.path}/$path').toString(),
        data: body,
        options: Options(
          method: method,
          contentType: body == null ? null : 'application/json',
          followRedirects: false,
          validateStatus: (_) => true,
          headers: token == null ? null : {'Authorization': 'Bearer $token'},
        ),
      );
      final data = response.data;
      if (response.statusCode == success) {
        if (success == 204) return null;
        if (data is Map<String, dynamic>) return data;
        throw const SessionFailure('RESPONSE_INVALID');
      }
      if (data is! Map<String, dynamic> ||
          data['code'] is! String ||
          !sessionErrorMessages.containsKey(data['code'])) {
        throw const SessionFailure('RESPONSE_INVALID');
      }
      throw SessionFailure(data['code'] as String);
    } on DioException {
      throw const SessionFailure('CONNECTION_ERROR');
    }
  }

  @override
  Future<AuthSession> signIn(String email, String password) async {
    final data = await _send(
      'POST',
      'sessions',
      201,
      body: {'email': email.trim(), 'password': password},
    );
    try {
      return AuthSession.created(data!);
    } on FormatException {
      throw const SessionFailure('RESPONSE_INVALID');
    }
  }

  @override
  Future<AuthSession> check(String token) async {
    final data = await _send('GET', 'sessions/current', 200, token: token);
    try {
      return AuthSession.checked(token, data!);
    } on FormatException {
      throw const SessionFailure('RESPONSE_INVALID');
    }
  }

  @override
  Future<void> signOut(String token) async {
    await _send('DELETE', 'sessions/current', 204, token: token);
  }

  @override
  void close() => _dio.close(force: true);
}
