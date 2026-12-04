import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

/// Keeps the session token between launches. Only the token is stored: no
/// password, e-mail or account data.
abstract interface class SessionStore {
  Future<String?> read();
  Future<void> write(String token);
  Future<void> clear();
}

final sessionStoreProvider = Provider<SessionStore>(
  (ref) => const SecureSessionStore(FlutterSecureStorage()),
);

/// Android Keystore-backed storage, not the plain preferences file.
class SecureSessionStore implements SessionStore {
  const SecureSessionStore(this.storage);
  final FlutterSecureStorage storage;
  static const key = 'kora.session.token.v1';

  @override
  Future<String?> read() => storage.read(key: key);

  @override
  Future<void> write(String token) => storage.write(key: key, value: token);

  @override
  Future<void> clear() => storage.delete(key: key);
}
