import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../onboarding/registration_controller.dart' show apiConfigProvider;
import 'session_models.dart';
import 'session_repository.dart';
import 'session_store.dart';

final sessionRepositoryProvider = Provider<SessionRepository>((ref) {
  final repository = HttpSessionRepository(ref.watch(apiConfigProvider));
  ref.onDispose(repository.close);
  return repository;
});

enum SessionStatus {
  /// Reading the stored token and asking the service about it.
  restoring,
  signedOut,
  signedIn,

  /// A token is stored but the service could not be reached to confirm it.
  unconfirmed,
}

class SessionState {
  const SessionState({
    this.status = SessionStatus.restoring,
    this.account,
    this.busy = false,
    this.failure,
  });
  final SessionStatus status;
  final SessionAccount? account;
  final bool busy;
  final SessionFailure? failure;
}

final sessionControllerProvider =
    NotifierProvider<SessionController, SessionState>(SessionController.new);

class SessionController extends Notifier<SessionState> {
  String? _token;

  @override
  SessionState build() {
    ref.onDispose(() => _token = null);
    Future.microtask(() {
      if (ref.mounted) restore();
    });
    return const SessionState();
  }

  /// For the features that call the service on behalf of the signed-in account.
  String? get token => state.status == SessionStatus.signedIn ? _token : null;

  /// The service refused the token: forget it without calling the service.
  Future<void> expire() async {
    await _forget();
    if (ref.mounted) {
      state = const SessionState(status: SessionStatus.signedOut);
    }
  }

  SessionStore get _store => ref.read(sessionStoreProvider);
  SessionRepository get _repository => ref.read(sessionRepositoryProvider);

  Future<void> _forget() async {
    _token = null;
    try {
      await _store.clear();
    } catch (_) {
      // Storage unavailable: nothing is kept in memory either.
    }
  }

  /// Runs at launch and from the retry button when the service was unreachable.
  Future<void> restore() async {
    if (state.busy) return;
    state = SessionState(
      status: state.status,
      account: state.account,
      busy: true,
    );
    String? token = _token;
    try {
      // A storage that never answers must not leave the profile waiting.
      token ??= await _store.read().timeout(const Duration(seconds: 5));
    } catch (_) {
      token = null;
    }
    if (!ref.mounted) return;
    if (token == null || token.isEmpty) {
      state = const SessionState(status: SessionStatus.signedOut);
      return;
    }
    _token = token;
    try {
      final session = await _repository.check(token);
      if (!ref.mounted) return;
      state = SessionState(
        status: SessionStatus.signedIn,
        account: session.account,
      );
    } on SessionFailure catch (failure) {
      if (failure.rejected) await _forget();
      if (!ref.mounted) return;
      state = failure.rejected
          ? const SessionState(status: SessionStatus.signedOut)
          : SessionState(status: SessionStatus.unconfirmed, failure: failure);
    }
  }

  /// Returns true when the session was opened.
  Future<bool> signIn(String email, String password) async {
    if (state.busy) return false;
    state = SessionState(status: state.status, busy: true);
    try {
      final session = await _repository.signIn(email, password);
      _token = session.token;
      try {
        await _store.write(session.token);
      } catch (_) {
        // The session still works until the app closes.
      }
      if (!ref.mounted) return false;
      state = SessionState(
        status: SessionStatus.signedIn,
        account: session.account,
      );
      return true;
    } on SessionFailure catch (failure) {
      if (ref.mounted) {
        state = SessionState(status: SessionStatus.signedOut, failure: failure);
      }
      return false;
    }
  }

  void clearFailure() {
    if (state.failure != null && !state.busy) {
      state = SessionState(status: state.status, account: state.account);
    }
  }

  /// Always leaves the phone signed out, even if the service is unreachable;
  /// the server-side session then ends on its own expiry.
  Future<void> signOut() async {
    if (state.busy) return;
    final token = _token;
    state = SessionState(
      status: state.status,
      account: state.account,
      busy: true,
    );
    if (token != null) {
      try {
        await _repository.signOut(token);
      } on SessionFailure {
        // Signing out locally must not depend on the network.
      }
    }
    await _forget();
    if (ref.mounted) {
      state = const SessionState(status: SessionStatus.signedOut);
    }
  }
}
