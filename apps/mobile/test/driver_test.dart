import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:kora_mobile/app.dart';
import 'package:kora_mobile/core/appearance/appearance_repository.dart';
import 'package:kora_mobile/features/driver/driver_controller.dart';
import 'package:kora_mobile/features/driver/driver_models.dart';
import 'package:kora_mobile/features/driver/driver_repository.dart';
import 'package:kora_mobile/features/onboarding/onboarding_controller.dart';
import 'package:kora_mobile/features/onboarding/onboarding_models.dart';
import 'package:kora_mobile/features/session/session_controller.dart';
import 'package:kora_mobile/features/session/session_store.dart';
import 'package:material_ui/material_ui.dart';

import 'appearance_controller_test.dart' show MemoryAppearanceRepository;
import 'session_test.dart'
    show FakeSessionRepository, MemorySessionStore, goodToken;

Map<String, dynamic> answer({
  String stage = 'draft',
  int appeals = 0,
  String? reason,
  String? next,
  bool canSubmit = true,
  bool canAppeal = false,
  bool available = true,
  Map<String, dynamic>? application,
}) => {
  'available': available,
  'authorization': available
      ? {
          'version': 'driver-test-v1',
          'text': 'Texto sintético de autorización.',
        }
      : null,
  'limits': {
    'document_types': ['CC', 'CE', 'PPT'],
    'license_categories': ['B1', 'B2', 'B3', 'C1', 'C2', 'C3'],
  },
  'review': {
    'stage': stage,
    'appeals_used': appeals,
    'reason': reason,
    'next_application_at': next,
    'can_submit': canSubmit && available,
    'can_appeal': canAppeal,
  },
  'application': application,
};

const sentApplication = {
  'id': '7d1c3a52-0a55-4a5e-8b54-6c3c0a2f9b11',
  'legal_name': 'Ana María Prueba',
  'document_type': 'CC',
  'document_number': '1098765432',
  'license_number': '1098765432',
  'license_category': 'B1',
  'license_expires_on': '2030-05-01',
  'vehicle_plate': 'ABC123',
  'vehicle_brand': 'Renault',
  'vehicle_model': 'Logan',
  'vehicle_year': 2019,
  'vehicle_color': 'Gris',
};

class FakeDriverRepository implements DriverRepository {
  FakeDriverRepository([Map<String, dynamic>? start])
    : current = start ?? answer();
  Map<String, dynamic> current;
  DriverFailure? failure;
  final submitted = <Map<String, Object?>>[];
  final appeals = <String>[];

  @override
  Future<DriverSnapshot> fetch(String token) async {
    if (failure != null) throw failure!;
    return DriverSnapshot.fromJson(current);
  }

  @override
  Future<DriverSnapshot> submit(String token, Map<String, Object?> body) async {
    if (failure != null) throw failure!;
    submitted.add(body);
    current = answer(
      stage: 'pending',
      canSubmit: false,
      application: sentApplication,
    );
    return DriverSnapshot.fromJson(current);
  }

  @override
  Future<DriverSnapshot> appeal(String token, String reason) async {
    if (failure != null) throw failure!;
    appeals.add(reason);
    current = answer(stage: 'appeal_pending', appeals: 1, canSubmit: false);
    return DriverSnapshot.fromJson(current);
  }

  @override
  void close() {}
}

void main() {
  test('reads the review exactly as the service reports it', () {
    final snapshot = DriverSnapshot.fromJson(
      answer(
        stage: 'rejected',
        appeals: 1,
        reason: 'La licencia no corresponde.',
        next: '2027-01-02T15:00:00+00:00',
        canSubmit:
            true, // Legacy response with a premature date and permission.
        canAppeal: true,
      ),
    );
    expect(snapshot.review.stage, ReviewStage.rejected);
    expect(snapshot.review.allowsAppeal, isTrue);
    expect(snapshot.review.nextApplicationAt, DateTime.utc(2027, 1, 2, 15));
    expect(snapshot.canSubmit, isFalse);
    expect(
      DriverSnapshot.fromJson(answer(available: false)).available,
      isFalse,
    );
    for (final broken in [
      {...answer(), 'review': null},
      {
        ...answer(),
        'review': {...answer()['review'] as Map, 'stage': 'aprobada'},
      },
      {
        ...answer(),
        'review': {...answer()['review'] as Map, 'appeals_used': 3},
      },
      {
        ...answer(),
        'review': {...answer()['review'] as Map, 'next_application_at': 'x'},
      },
      {
        ...answer(),
        'authorization': {'version': 'v', 'text': ' '},
      },
    ]) {
      expect(
        () => DriverSnapshot.fromJson(Map<String, dynamic>.from(broken)),
        throwsFormatException,
      );
    }
  });

  group('controller', () {
    ProviderContainer container(
      FakeDriverRepository repository, {
      String? token = goodToken,
    }) {
      final result = ProviderContainer(
        overrides: [
          sessionStoreProvider.overrideWithValue(MemorySessionStore(token)),
          sessionRepositoryProvider.overrideWithValue(FakeSessionRepository()),
          driverRepositoryProvider.overrideWithValue(repository),
        ],
      );
      addTearDown(result.dispose);
      return result;
    }

    Future<void> settle(ProviderContainer scope) async {
      scope.listen(driverControllerProvider, (_, _) {});
      await pumpEventQueue();
    }

    test(
      'without a session nothing is asked and the review is unavailable',
      () async {
        final repository = FakeDriverRepository();
        final scope = container(repository, token: null);
        await settle(scope);
        expect(scope.read(driverControllerProvider).signedIn, isFalse);
        expect(scope.read(driverReviewProvider).stage, ReviewStage.unavailable);
        expect(
          await scope.read(driverControllerProvider.notifier).submit({}),
          isFalse,
        );
        expect(repository.submitted, isEmpty);
      },
    );

    test('loads, submits and appeals with the session token', () async {
      final repository = FakeDriverRepository();
      final scope = container(repository);
      await settle(scope);
      expect(scope.read(driverReviewProvider).stage, ReviewStage.draft);
      final controller = scope.read(driverControllerProvider.notifier);
      expect(await controller.submit({'legal_name': 'Ana Prueba'}), isTrue);
      expect(scope.read(driverReviewProvider).stage, ReviewStage.pending);
      repository.current = answer(
        stage: 'rejected',
        reason: 'Motivo de prueba.',
        canSubmit: false,
        canAppeal: true,
      );
      await controller.refresh();
      expect(scope.read(driverReviewProvider).allowsAppeal, isTrue);
      expect(await controller.appeal('Solicito revisar la decisión.'), isTrue);
      expect(scope.read(driverReviewProvider).stage, ReviewStage.appealPending);
      expect(repository.appeals, ['Solicito revisar la decisión.']);
    });

    test('a failure keeps the last confirmed state and its message', () async {
      final repository = FakeDriverRepository();
      final scope = container(repository);
      await settle(scope);
      repository.failure = const DriverFailure(
        'VALIDATION_ERROR',
        fields: {'vehicle_plate': 'Escribe la placa del automóvil'},
      );
      final controller = scope.read(driverControllerProvider.notifier);
      expect(await controller.submit({}), isFalse);
      final state = scope.read(driverControllerProvider);
      expect(state.failure!.fields.keys, ['vehicle_plate']);
      expect(state.snapshot!.review.stage, ReviewStage.draft);
      expect(state.failure.toString(), 'DriverFailure(VALIDATION_ERROR)');
      controller.clearFailure();
      expect(scope.read(driverControllerProvider).failure, isNull);
    });

    test('an ended session signs the phone out', () async {
      final repository = FakeDriverRepository();
      final store = MemorySessionStore(goodToken);
      final scope = ProviderContainer(
        overrides: [
          sessionStoreProvider.overrideWithValue(store),
          sessionRepositoryProvider.overrideWithValue(FakeSessionRepository()),
          driverRepositoryProvider.overrideWithValue(repository),
        ],
      );
      addTearDown(scope.dispose);
      await settle(scope);
      repository.failure = const DriverFailure('SESSION_INVALID');
      await scope.read(driverControllerProvider.notifier).refresh();
      await pumpEventQueue();
      expect(
        scope.read(sessionControllerProvider).status,
        SessionStatus.signedOut,
      );
      expect(store.token, isNull);
      expect(scope.read(driverControllerProvider).signedIn, isFalse);
    });
  });

  group('screens', () {
    Future<void> launch(
      WidgetTester tester,
      FakeDriverRepository repository, {
      String? token = goodToken,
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
            sessionStoreProvider.overrideWithValue(MemorySessionStore(token)),
            sessionRepositoryProvider.overrideWithValue(
              FakeSessionRepository(),
            ),
            driverRepositoryProvider.overrideWithValue(repository),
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

    Future<void> open(WidgetTester tester, String entry) async {
      await reveal(tester, find.text(entry));
      await tester.tap(find.text(entry));
      await tester.pumpAndSettle();
    }

    Future<void> choose(WidgetTester tester, String key, String option) async {
      // A focused text field would pull the list back to itself.
      FocusManager.instance.primaryFocus?.unfocus();
      await tester.pumpAndSettle();
      await reveal(tester, find.byKey(Key(key)));
      await tester.tap(find.byKey(Key(key)));
      await tester.pumpAndSettle();
      await tester.tap(find.text(option).last);
      await tester.pumpAndSettle();
    }

    Future<void> fill(WidgetTester tester, Map<String, String> values) async {
      for (final entry in values.entries) {
        final finder = find.byKey(Key('driver-${entry.key}'));
        await reveal(tester, finder);
        await tester.enterText(finder, entry.value);
      }
    }

    const typed = {
      'legal_name': 'Ana María Prueba',
      'document_number': '1098765432',
      'license_number': '1098765432',
      'license_expires_on': '01/05/2099',
      'vehicle_plate': 'ABC123',
      'vehicle_brand': 'Renault',
      'vehicle_model': 'Logan',
      'vehicle_year': '2019',
      'vehicle_color': 'Gris',
    };

    testWidgets('without a session the form asks to sign in', (tester) async {
      final repository = FakeDriverRepository();
      await launch(tester, repository, token: null);
      await open(tester, 'Ser conductora');
      await reveal(tester, find.byKey(const Key('driver-login')));
      expect(find.byKey(const Key('driver-submit')), findsNothing);
      await tester.tap(find.byKey(const Key('driver-login')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('login-email')), findsOneWidget);
    });

    testWidgets('stays closed while no authorization is published', (
      tester,
    ) async {
      await launch(tester, FakeDriverRepository(answer(available: false)));
      await open(tester, 'Ser conductora');
      await reveal(tester, find.byKey(const Key('driver-submit')));
      expect(
        tester
            .widget<FilledButton>(find.byKey(const Key('driver-submit')))
            .onPressed,
        isNull,
      );
      expect(find.byKey(const Key('driver-legal_name')), findsNothing);
    });

    testWidgets('sends the form only with the authorization accepted', (
      tester,
    ) async {
      final repository = FakeDriverRepository();
      await launch(tester, repository);
      await open(tester, 'Ser conductora');

      // Empty form: nothing is sent and each field is marked.
      await reveal(tester, find.byKey(const Key('driver-submit')));
      await tester.tap(find.byKey(const Key('driver-submit')));
      await tester.pumpAndSettle();
      expect(repository.submitted, isEmpty);
      expect(
        find.byKey(const Key('driver-authorization-error')),
        findsOneWidget,
      );

      await fill(tester, typed);
      await choose(tester, 'driver-document_type', 'Cédula de ciudadanía');
      await choose(tester, 'driver-license_category', 'B1');

      // Complete data without the authorization: still nothing is sent.
      await reveal(tester, find.byKey(const Key('driver-submit')));
      await tester.tap(find.byKey(const Key('driver-submit')));
      await tester.pumpAndSettle();
      expect(repository.submitted, isEmpty);

      await reveal(tester, find.byKey(const Key('driver-authorization-text')));
      expect(find.text('Texto sintético de autorización.'), findsOneWidget);
      await reveal(tester, find.byKey(const Key('driver-authorization')));
      await tester.tap(find.byKey(const Key('driver-authorization')));
      await tester.pumpAndSettle();
      await reveal(tester, find.byKey(const Key('driver-submit')));
      await tester.tap(find.byKey(const Key('driver-submit')));
      await tester.pumpAndSettle();

      expect(repository.submitted.single, {
        'legal_name': 'Ana María Prueba',
        'document_type': 'CC',
        'document_number': '1098765432',
        'license_number': '1098765432',
        'license_category': 'B1',
        'license_expires_on': '2099-05-01',
        'vehicle_plate': 'ABC123',
        'vehicle_brand': 'Renault',
        'vehicle_model': 'Logan',
        'vehicle_year': 2019,
        'vehicle_color': 'Gris',
        'authorization': {'accepted': true, 'version': 'driver-test-v1'},
      });
      // The status screen opens with what the service confirmed.
      expect(find.text('Estamos revisando tu solicitud'), findsOneWidget);
    });

    testWidgets('corrections reopen the form with the values sent', (
      tester,
    ) async {
      final repository = FakeDriverRepository(
        answer(
          stage: 'corrections',
          reason: 'La placa no coincide con el modelo.',
          application: sentApplication,
        ),
      );
      await launch(tester, repository);
      await open(tester, 'Mi solicitud');
      expect(find.text('Hay detalles por corregir'), findsOneWidget);
      await reveal(tester, find.byKey(const Key('status-request')));
      expect(find.text('Corregir y reenviar'), findsOneWidget);
      await tester.tap(find.byKey(const Key('status-request')));
      await tester.pumpAndSettle();
      expect(find.text('La placa no coincide con el modelo.'), findsOneWidget);
      await reveal(tester, find.byKey(const Key('driver-vehicle_plate')));
      expect(
        tester
            .widget<TextFormField>(
              find.byKey(const Key('driver-vehicle_plate')),
            )
            .controller!
            .text,
        'ABC123',
      );
      await reveal(tester, find.byKey(const Key('driver-license_expires_on')));
      expect(find.text('01/05/2030'), findsOneWidget);
    });

    testWidgets('a rejection can be appealed from the status screen', (
      tester,
    ) async {
      final repository = FakeDriverRepository(
        answer(
          stage: 'rejected',
          reason: 'La licencia no corresponde a la categoría.',
          next: '2027-01-02T15:00:00+00:00',
          canSubmit: false,
          canAppeal: true,
        ),
      );
      await launch(tester, repository);
      await open(tester, 'Mi solicitud');
      expect(find.text('Tu solicitud fue rechazada'), findsOneWidget);
      await reveal(tester, find.byKey(const Key('status-appeal')));
      await tester.tap(find.byKey(const Key('status-appeal')));
      await tester.pumpAndSettle();

      await reveal(tester, find.byKey(const Key('appeal-reason')));
      await tester.enterText(
        find.byKey(const Key('appeal-reason')),
        'Muy corto',
      );
      await reveal(tester, find.byKey(const Key('appeal-submit')));
      await tester.tap(find.byKey(const Key('appeal-submit')));
      await tester.pumpAndSettle();
      expect(repository.appeals, isEmpty);

      await reveal(tester, find.byKey(const Key('appeal-reason')));
      await tester.enterText(
        find.byKey(const Key('appeal-reason')),
        'Mi licencia está vigente y es de categoría B1.',
      );
      await reveal(tester, find.byKey(const Key('appeal-submit')));
      await tester.tap(find.byKey(const Key('appeal-submit')));
      await tester.pumpAndSettle();
      expect(repository.appeals, [
        'Mi licencia está vigente y es de categoría B1.',
      ]);
      expect(find.text('Tu apelación está en revisión'), findsOneWidget);
    });

    testWidgets('the form stays usable at 200 percent text', (tester) async {
      await launch(tester, FakeDriverRepository(), textScale: 2);
      await open(tester, 'Ser conductora');
      await reveal(tester, find.byKey(const Key('driver-submit')));
      expect(tester.takeException(), isNull);
    });
  });
}
