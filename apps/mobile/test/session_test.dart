import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:kora_mobile/app.dart';
import 'package:kora_mobile/core/appearance/appearance_repository.dart';
import 'package:kora_mobile/features/session/session_controller.dart';
import 'package:kora_mobile/features/session/session_models.dart';
import 'package:kora_mobile/features/session/session_repository.dart';
import 'package:kora_mobile/features/session/session_store.dart';
import 'package:material_ui/material_ui.dart';

import 'appearance_controller_test.dart' show MemoryAppearanceRepository;

const accountId = '2f0c9d6e-5f0a-4b7e-9a39-0c3f6f1d2a10';
const goodToken = 'tok-0123456789abcdefghijklmnopqrstuvwxyzABCDE';
const password = 'PruebaKora2026!';

Map<String, dynamic> accountJson({String intent = 'passenger'}) => {
  'id': accountId,
  'display_name': 'Ana Prueba',
  'roles': ['passenger'],
  'onboarding_intent': intent,
  'driver_approved': false,
  'driver_review_status': 'not_submitted',
  'created_at': '2026-12-03T17:02:35+00:00',
};

class MemorySessionStore implements SessionStore {
  MemorySessionStore([this.token]);
  String? token;
  @override
  Future<String?> read() async => token;
  @override
  Future<void> write(String value) async => token = value;
  @override
  Future<void> clear() async => token = null;
}

class FakeSessionRepository implements SessionRepository {
  SessionFailure? signInFailure, checkFailure, signOutFailure;
  final calls = <String>[];
  String intent = 'passenger';

  AuthSession _session(String token) => AuthSession.checked(token, {
    'expires_at': '2027-01-02T17:02:35+00:00',
    'account': accountJson(intent: intent),
  });

  @override
  Future<AuthSession> signIn(String email, String secret) async {
    calls.add('signIn:${email.trim()}');
    if (signInFailure != null) throw signInFailure!;
    if (secret != password) throw const SessionFailure('INVALID_CREDENTIALS');
    return _session(goodToken);
  }

  @override
  Future<AuthSession> check(String token) async {
    calls.add('check');
    if (checkFailure != null) throw checkFailure!;
    return _session(token);
  }

  @override
  Future<void> signOut(String token) async {
    calls.add('signOut');
    if (signOutFailure != null) throw signOutFailure!;
  }

  @override
  void close() {}
}

void main() {
  ProviderContainer container(
    MemorySessionStore store,
    FakeSessionRepository repository,
  ) {
    final result = ProviderContainer(
      overrides: [
        sessionStoreProvider.overrideWithValue(store),
        sessionRepositoryProvider.overrideWithValue(repository),
      ],
    );
    addTearDown(result.dispose);
    return result;
  }

  Future<SessionState> settled(ProviderContainer scope) async {
    scope.read(sessionControllerProvider);
    await pumpEventQueue();
    return scope.read(sessionControllerProvider);
  }

  group('session controller', () {
    test('starts signed out when nothing is stored', () async {
      final repository = FakeSessionRepository();
      final state = await settled(container(MemorySessionStore(), repository));
      expect(state.status, SessionStatus.signedOut);
      expect(repository.calls, isEmpty);
    });

    test('restores a stored session the service still accepts', () async {
      final state = await settled(
        container(MemorySessionStore(goodToken), FakeSessionRepository()),
      );
      expect(state.status, SessionStatus.signedIn);
      expect(state.account!.name, 'Ana Prueba');
      expect(state.account!.profileLabel, 'Pasajera');
    });

    test('forgets a stored session the service rejects', () async {
      final store = MemorySessionStore(goodToken);
      final repository = FakeSessionRepository()
        ..checkFailure = const SessionFailure('SESSION_INVALID');
      final state = await settled(container(store, repository));
      expect(state.status, SessionStatus.signedOut);
      expect(store.token, isNull);
    });

    test('keeps the session when the service cannot be reached', () async {
      final store = MemorySessionStore(goodToken);
      final repository = FakeSessionRepository()
        ..checkFailure = const SessionFailure('CONNECTION_ERROR');
      final scope = container(store, repository);
      final state = await settled(scope);
      expect(state.status, SessionStatus.unconfirmed);
      expect(store.token, goodToken);
      repository.checkFailure = null;
      await scope.read(sessionControllerProvider.notifier).restore();
      expect(
        scope.read(sessionControllerProvider).status,
        SessionStatus.signedIn,
      );
    });

    test('signs in, stores only the token and signs out', () async {
      final store = MemorySessionStore();
      final repository = FakeSessionRepository()..intent = 'driver';
      final scope = container(store, repository);
      await settled(scope);
      final controller = scope.read(sessionControllerProvider.notifier);
      expect(await controller.signIn(' ana@example.org ', password), isTrue);
      expect(store.token, goodToken);
      final state = scope.read(sessionControllerProvider);
      expect(state.status, SessionStatus.signedIn);
      expect(state.account!.profileLabel, 'Pasajera · Quiere conducir');

      repository.signOutFailure = const SessionFailure('CONNECTION_ERROR');
      await controller.signOut();
      expect(
        scope.read(sessionControllerProvider).status,
        SessionStatus.signedOut,
      );
      expect(store.token, isNull);
      expect(repository.calls, ['signIn:ana@example.org', 'signOut']);
    });

    test('a wrong password leaves the phone signed out', () async {
      final store = MemorySessionStore();
      final scope = container(store, FakeSessionRepository());
      await settled(scope);
      final controller = scope.read(sessionControllerProvider.notifier);
      expect(await controller.signIn('ana@example.org', 'otra'), isFalse);
      final state = scope.read(sessionControllerProvider);
      expect(state.status, SessionStatus.signedOut);
      expect(state.failure!.message, 'Correo o contraseña incorrectos');
      expect(state.failure.toString(), 'SessionFailure(INVALID_CREDENTIALS)');
      expect(store.token, isNull);
      controller.clearFailure();
      expect(scope.read(sessionControllerProvider).failure, isNull);
    });
  });

  group('session answers', () {
    test('a sign-in answer needs a token, an expiry and an account', () {
      final valid = {
        'token': goodToken,
        'expires_at': '2027-01-02T17:02:35+00:00',
        'account': accountJson(),
      };
      expect(AuthSession.created(valid).account.id, accountId);
      for (final broken in [
        {...valid, 'token': 'short'},
        {...valid, 'token': 5},
        {...valid, 'expires_at': 'mañana'},
        {...valid, 'account': null},
        {
          ...valid,
          'account': {...accountJson(), 'id': 'no-es-uuid'},
        },
        {
          ...valid,
          'account': {...accountJson(), 'roles': <String>[]},
        },
        {
          ...valid,
          'account': {...accountJson(), 'display_name': ' '},
        },
        {
          ...valid,
          'account': {...accountJson(), 'onboarding_intent': 'admin'},
        },
      ]) {
        expect(() => AuthSession.created(broken), throwsFormatException);
      }
    });
  });

  group('screens', () {
    Future<void> launch(
      WidgetTester tester,
      MemorySessionStore store,
      FakeSessionRepository repository, {
      double textScale = 1,
    }) async {
      tester.view.physicalSize = const Size(390, 844);
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.resetPhysicalSize);
      addTearDown(tester.view.resetDevicePixelRatio);
      await tester.pumpWidget(
        ProviderScope(
          overrides: [
            appearanceRepositoryProvider.overrideWithValue(
              MemoryAppearanceRepository(),
            ),
            sessionStoreProvider.overrideWithValue(store),
            sessionRepositoryProvider.overrideWithValue(repository),
          ],
          child: MediaQuery(
            data: MediaQueryData(
              size: const Size(390, 844),
              textScaler: TextScaler.linear(textScale),
            ),
            child: const KoraApp(),
          ),
        ),
      );
      await tester.pumpAndSettle();
      await tester.tap(find.text('Perfil'));
      await tester.pumpAndSettle();
    }

    Future<void> reveal(WidgetTester tester, Finder finder) async {
      await tester.scrollUntilVisible(
        finder,
        160,
        scrollable: find.byType(Scrollable).last,
      );
      await Scrollable.ensureVisible(tester.element(finder), alignment: .4);
      await tester.pumpAndSettle();
    }

    testWidgets('signs in from the profile and signs out again', (
      tester,
    ) async {
      final store = MemorySessionStore();
      final repository = FakeSessionRepository();
      await launch(tester, store, repository);
      expect(find.text('Köra, a tu estilo.'), findsOneWidget);
      expect(find.byKey(const Key('logout')), findsNothing);

      await tester.tap(find.byKey(const Key('login-entry')));
      await tester.pumpAndSettle();
      expect(find.text('Ingresar'), findsOneWidget);

      // Empty form: nothing is sent.
      await reveal(tester, find.byKey(const Key('login-submit')));
      await tester.tap(find.byKey(const Key('login-submit')));
      await tester.pumpAndSettle();
      expect(find.text('Escribe tu correo'), findsOneWidget);
      expect(find.text('Escribe tu contraseña'), findsOneWidget);
      expect(repository.calls, isEmpty);

      // Wrong password: message shown, password cleared.
      await tester.enterText(
        find.byKey(const Key('login-email')),
        'ana@example.org',
      );
      await tester.enterText(find.byKey(const Key('login-password')), 'otra');
      await reveal(tester, find.byKey(const Key('login-submit')));
      await tester.tap(find.byKey(const Key('login-submit')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('login-error')), findsOneWidget);
      expect(find.text('Correo o contraseña incorrectos'), findsOneWidget);
      expect(
        tester
            .widget<TextFormField>(find.byKey(const Key('login-password')))
            .controller!
            .text,
        isEmpty,
      );

      await tester.enterText(find.byKey(const Key('login-password')), password);
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('login-error')), findsNothing);
      await reveal(tester, find.byKey(const Key('login-submit')));
      await tester.tap(find.byKey(const Key('login-submit')));
      await tester.pumpAndSettle();

      expect(find.text('Hola, Ana Prueba.'), findsOneWidget);
      expect(find.text('Pasajera'), findsOneWidget);
      expect(find.byKey(const Key('login-entry')), findsNothing);
      expect(store.token, goodToken);

      await reveal(tester, find.byKey(const Key('logout')));
      await tester.tap(find.byKey(const Key('logout')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('logout')), findsNothing);
      expect(store.token, isNull);
      await tester.drag(find.byType(Scrollable).last, const Offset(0, 900));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('login-entry')), findsOneWidget);
      expect(find.text('Köra, a tu estilo.'), findsOneWidget);
    });

    testWidgets('a stored session opens the profile already signed in', (
      tester,
    ) async {
      await launch(
        tester,
        MemorySessionStore(goodToken),
        FakeSessionRepository(),
      );
      expect(find.text('Hola, Ana Prueba.'), findsOneWidget);
      expect(find.byKey(const Key('login-entry')), findsNothing);
    });

    testWidgets('offers a retry when the session cannot be confirmed', (
      tester,
    ) async {
      final repository = FakeSessionRepository()
        ..checkFailure = const SessionFailure('CONNECTION_ERROR');
      await launch(tester, MemorySessionStore(goodToken), repository);
      expect(find.text('No pudimos comprobar tu sesión'), findsOneWidget);
      repository.checkFailure = null;
      await tester.tap(find.byKey(const Key('session-retry')));
      await tester.pumpAndSettle();
      expect(find.text('Hola, Ana Prueba.'), findsOneWidget);
    });

    testWidgets('login and profile stay usable at 200 percent text', (
      tester,
    ) async {
      await launch(
        tester,
        MemorySessionStore(),
        FakeSessionRepository(),
        textScale: 2,
      );
      expect(tester.takeException(), isNull);
      await reveal(tester, find.byKey(const Key('login-entry')));
      await tester.tap(find.byKey(const Key('login-entry')));
      await tester.pumpAndSettle();
      await reveal(tester, find.byKey(const Key('login-submit')));
      expect(tester.takeException(), isNull);
    });
  });
}
