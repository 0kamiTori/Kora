import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../onboarding/registration_controller.dart' show apiConfigProvider;
import '../session/session_controller.dart';
import 'driver_models.dart';
import 'driver_repository.dart';

final driverRepositoryProvider = Provider<DriverRepository>((ref) {
  final repository = HttpDriverRepository(ref.watch(apiConfigProvider));
  ref.onDispose(repository.close);
  return repository;
});

class DriverState {
  const DriverState({
    this.signedIn = false,
    this.loading = false,
    this.sending = false,
    this.snapshot,
    this.failure,
  });
  final bool signedIn, loading, sending;
  final DriverSnapshot? snapshot;
  final DriverFailure? failure;
}

final driverControllerProvider =
    NotifierProvider<DriverController, DriverState>(DriverController.new);

class DriverController extends Notifier<DriverState> {
  @override
  DriverState build() {
    final signedIn = ref.watch(
      sessionControllerProvider.select(
        (session) => session.status == SessionStatus.signedIn,
      ),
    );
    if (!signedIn) return const DriverState();
    Future.microtask(() {
      if (ref.mounted) refresh();
    });
    return const DriverState(signedIn: true, loading: true);
  }

  String? get _token => ref.read(sessionControllerProvider.notifier).token;

  Future<void> _fail(DriverFailure failure) async {
    if (failure.sessionEnded) {
      // The session provider rebuilds this controller as signed out.
      await ref.read(sessionControllerProvider.notifier).expire();
      return;
    }
    if (ref.mounted) {
      state = DriverState(
        signedIn: true,
        snapshot: state.snapshot,
        failure: failure,
      );
    }
  }

  Future<void> refresh() async {
    final token = _token;
    if (token == null || !state.signedIn || state.sending) return;
    state = DriverState(
      signedIn: true,
      loading: true,
      snapshot: state.snapshot,
    );
    try {
      final snapshot = await ref.read(driverRepositoryProvider).fetch(token);
      if (ref.mounted) state = DriverState(signedIn: true, snapshot: snapshot);
    } on DriverFailure catch (failure) {
      await _fail(failure);
    }
  }

  Future<bool> _send(Future<DriverSnapshot> Function(String token) call) async {
    final token = _token;
    if (token == null || !state.signedIn || state.sending) return false;
    state = DriverState(
      signedIn: true,
      sending: true,
      snapshot: state.snapshot,
    );
    try {
      final snapshot = await call(token);
      if (ref.mounted) state = DriverState(signedIn: true, snapshot: snapshot);
      return true;
    } on DriverFailure catch (failure) {
      await _fail(failure);
      return false;
    }
  }

  /// Returns true when the service stored the application.
  Future<bool> submit(Map<String, Object?> body) =>
      _send((token) => ref.read(driverRepositoryProvider).submit(token, body));

  /// Returns true when the service registered the appeal.
  Future<bool> appeal(String reason) => _send(
    (token) => ref.read(driverRepositoryProvider).appeal(token, reason),
  );

  void clearFailure() {
    if (state.failure != null && !state.sending) {
      state = DriverState(signedIn: true, snapshot: state.snapshot);
    }
  }
}
