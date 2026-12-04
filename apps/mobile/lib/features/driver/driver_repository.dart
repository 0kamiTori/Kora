import 'package:dio/dio.dart';

import '../../core/network/api_config.dart';
import 'driver_models.dart';

abstract interface class DriverRepository {
  Future<DriverSnapshot> fetch(String token);
  Future<DriverSnapshot> submit(String token, Map<String, Object?> body);
  Future<DriverSnapshot> appeal(String token, String reason);
  void close();
}

class HttpDriverRepository implements DriverRepository {
  HttpDriverRepository(this.config, {Dio? dio})
    : _dio =
          dio ??
          Dio(
            BaseOptions(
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

  Future<DriverSnapshot> _send(
    String method,
    String path,
    String token, {
    Map<String, Object?>? body,
  }) async {
    final base = config.uri;
    if (base == null) throw const DriverFailure('APPLICATIONS_UNAVAILABLE');
    try {
      final response = await _dio.request<Object?>(
        base.replace(path: '${base.path}/$path').toString(),
        data: body,
        options: Options(
          method: method,
          contentType: body == null ? null : 'application/json',
          followRedirects: false,
          validateStatus: (_) => true,
          headers: {'Authorization': 'Bearer $token'},
        ),
      );
      final data = response.data;
      if (response.statusCode == 200 && data is Map<String, dynamic>) {
        try {
          return DriverSnapshot.fromJson(data);
        } on FormatException {
          throw const DriverFailure('RESPONSE_INVALID');
        }
      }
      if (data is! Map<String, dynamic> ||
          data['code'] is! String ||
          !driverErrorMessages.containsKey(data['code'])) {
        throw const DriverFailure('RESPONSE_INVALID');
      }
      final fields = <String, String>{};
      final errors = data['field_errors'];
      if (errors is List) {
        for (final item in errors) {
          if (item is Map<String, dynamic> &&
              item['field'] is String &&
              item['message'] is String) {
            fields[item['field'] as String] = item['message'] as String;
          }
        }
      }
      throw DriverFailure(data['code'] as String, fields: fields);
    } on DioException {
      throw const DriverFailure('CONNECTION_ERROR');
    }
  }

  @override
  Future<DriverSnapshot> fetch(String token) =>
      _send('GET', 'driver-application', token);

  @override
  Future<DriverSnapshot> submit(String token, Map<String, Object?> body) =>
      _send('PUT', 'driver-application', token, body: body);

  @override
  Future<DriverSnapshot> appeal(String token, String reason) => _send(
    'POST',
    'driver-application/appeal',
    token,
    body: {'reason': reason},
  );

  @override
  void close() => _dio.close(force: true);
}
