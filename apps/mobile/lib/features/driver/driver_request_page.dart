import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/theme/premium_theme.dart';
import '../onboarding/onboarding_models.dart';
import '../onboarding/onboarding_widgets.dart';
import 'driver_controller.dart';
import 'driver_models.dart';

class DriverRequestPage extends ConsumerStatefulWidget {
  const DriverRequestPage({super.key});
  @override
  ConsumerState<DriverRequestPage> createState() => _DriverRequestPageState();
}

class _DriverRequestPageState extends ConsumerState<DriverRequestPage> {
  static const _textFields = [
    'legal_name',
    'document_number',
    'license_number',
    'license_expires_on',
    'vehicle_plate',
    'vehicle_brand',
    'vehicle_model',
    'vehicle_year',
    'vehicle_color',
  ];
  final _form = GlobalKey<FormState>();
  final _controllers = {
    for (final name in _textFields) name: TextEditingController(),
  };
  String? _documentType, _licenseCategory;
  bool _accepted = false, _attempted = false, _filled = false;

  @override
  void dispose() {
    for (final controller in _controllers.values) {
      controller.dispose();
    }
    super.dispose();
  }

  /// Loads the values already sent when administration asked for corrections.
  void _prefill(DriverSnapshot snapshot) {
    if (_filled) return;
    _filled = true;
    final sent = snapshot.application;
    if (sent == null || snapshot.review.stage != ReviewStage.corrections) {
      return;
    }
    for (final name in _textFields) {
      _controllers[name]!.text = sent[name] ?? '';
    }
    final expires = DateTime.tryParse(sent['license_expires_on'] ?? '');
    if (expires != null) {
      _controllers['license_expires_on']!.text =
          '${expires.day.toString().padLeft(2, '0')}/'
          '${expires.month.toString().padLeft(2, '0')}/${expires.year}';
    }
    _documentType = snapshot.documentTypes.contains(sent['document_type'])
        ? sent['document_type']
        : null;
    _licenseCategory =
        snapshot.licenseCategories.contains(sent['license_category'])
        ? sent['license_category']
        : null;
  }

  Future<void> _submit(DriverSnapshot snapshot) async {
    setState(() => _attempted = true);
    final valid = _form.currentState?.validate() ?? false;
    if (!valid || !_accepted) return;
    FocusScope.of(context).unfocus();
    final expires = parseBirthDate(_controllers['license_expires_on']!.text)!;
    String text(String name) => _controllers[name]!.text.trim();
    final sent = await ref.read(driverControllerProvider.notifier).submit({
      'legal_name': text('legal_name'),
      'document_type': _documentType,
      'document_number': text('document_number'),
      'license_number': text('license_number'),
      'license_category': _licenseCategory,
      'license_expires_on':
          '${expires.year}-${expires.month.toString().padLeft(2, '0')}-'
          '${expires.day.toString().padLeft(2, '0')}',
      'vehicle_plate': text('vehicle_plate'),
      'vehicle_brand': text('vehicle_brand'),
      'vehicle_model': text('vehicle_model'),
      'vehicle_year': int.parse(text('vehicle_year')),
      'vehicle_color': text('vehicle_color'),
      'authorization': {
        'accepted': true,
        'version': snapshot.authorization!.version,
      },
    });
    if (!mounted) return;
    if (sent) {
      context.pushReplacement('/profile/driver/status');
    } else {
      setState(() => _accepted = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(driverControllerProvider);
    final snapshot = state.snapshot;
    if (snapshot != null) _prefill(snapshot);
    return OnboardingLayout(
      eyebrow: 'Conduce con Köra',
      title: 'Un nuevo camino.\nTu misma cuenta.',
      description: 'Solicita tu habilitación para conducir en Colombia. Por ahora, únicamente automóviles.',
      children: [
        OnboardingCard(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(
                Icons.directions_car_outlined,
                size: 36,
                color: Theme.of(context).colorScheme.primary,
              ),
              const SizedBox(height: 18),
              Text(
                'Antes de enviar',
                style: Theme.of(context).textTheme.titleLarge,
              ),
              const SizedBox(height: 10),
              const Text(
                'Tu cuenta de pasajera se conserva. Administración revisará tu solicitud antes de habilitar el perfil de conductora.',
              ),
            ],
          ),
        ),
        if (!state.signedIn) ...[
          ..._requirements(context),
          const OnboardingNotice(
            text: 'Para enviar tu solicitud necesitas ingresar con tu cuenta. Por ahora solo se piden datos escritos: sin fotografías ni biometría.',
          ),
          FilledButton(
            key: const Key('driver-login'),
            onPressed: () => context.push('/profile/login'),
            child: const Text('Ingresar para solicitar'),
          ),
        ] else if (snapshot == null) ...[
          if (state.loading)
            const OnboardingNotice(
              text: 'Consultando el servicio. La primera consulta puede tardar hasta un minuto.',
            ),
          if (state.failure != null) ...[
            _error(state.failure!.message),
            OutlinedButton(
              key: const Key('driver-retry'),
              onPressed: () =>
                  ref.read(driverControllerProvider.notifier).refresh(),
              child: const Text('Intentar de nuevo'),
            ),
          ],
        ] else if (!snapshot.available) ...[
          ..._requirements(context),
          const OnboardingNotice(
            text: 'Las solicitudes de conductora aún no están habilitadas. Falta publicar la autorización para tratar estos datos.',
          ),
          const FilledButton(
            key: Key('driver-submit'),
            onPressed: null,
            child: Text('Enviar solicitud'),
          ),
        ] else if (!snapshot.canSubmit) ...[
          OnboardingCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  snapshot.review.title,
                  key: const Key('driver-existing'),
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                const SizedBox(height: 8),
                const Text(
                  'Ya tienes una solicitud registrada. Consulta su estado para ver los siguientes pasos.',
                  style: TextStyle(color: KoraColors.muted),
                ),
              ],
            ),
          ),
        ] else
          _formSection(context, state, snapshot),
        const SizedBox(height: 12),
        OutlinedButton(
          onPressed: () => context.push('/profile/driver/status'),
          child: const Text('Consultar mi estado'),
        ),
      ],
    );
  }

  List<Widget> _requirements(BuildContext context) => [
    Text('Lo que necesitarás', style: Theme.of(context).textTheme.titleMedium),
    const SizedBox(height: 14),
    for (final item in const [
      ('Documento de identidad', 'Nombre legal, tipo y número de documento.'),
      ('Licencia de conducción', 'Número, categoría y fecha de vencimiento.'),
      ('Tu automóvil', 'Placa, marca, línea o modelo, año y color.'),
    ])
      OnboardingCard(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(item.$1, style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 8),
            Text(item.$2, style: const TextStyle(color: KoraColors.muted)),
          ],
        ),
      ),
  ];

  Widget _error(String text) => Padding(
    padding: const EdgeInsets.only(bottom: 12),
    child: Semantics(
      liveRegion: true,
      child: Text(
        text,
        key: const Key('driver-error'),
        style: const TextStyle(color: KoraColors.danger),
      ),
    ),
  );

  Widget _formSection(
    BuildContext context,
    DriverState state,
    DriverSnapshot snapshot,
  ) {
    final busy = state.sending;
    final server = state.failure?.fields ?? const <String, String>{};
    void edited(_) =>
        ref.read(driverControllerProvider.notifier).clearFailure();

    Widget field(
      String name,
      String label, {
      String? hint,
      String? Function(String value)? check,
      TextInputType? keyboard,
      TextCapitalization capitalization = TextCapitalization.none,
      List<TextInputFormatter>? formatters,
    }) => Padding(
      padding: const EdgeInsets.only(bottom: 18),
      child: TextFormField(
        key: Key('driver-$name'),
        controller: _controllers[name],
        enabled: !busy,
        onChanged: edited,
        keyboardType: keyboard,
        textCapitalization: capitalization,
        inputFormatters: formatters,
        textInputAction: TextInputAction.next,
        decoration: onboardingInput(
          label,
          hint: hint,
        ).copyWith(errorText: server[name]),
        validator: (value) {
          final text = (value ?? '').trim();
          if (text.isEmpty) return 'Este dato es obligatorio';
          return check?.call(text);
        },
      ),
    );

    Widget choice(
      String name,
      String label,
      List<String> options,
      String? selected,
      ValueChanged<String?> onChanged, {
      Map<String, String> names = const {},
    }) => Padding(
      padding: const EdgeInsets.only(bottom: 18),
      child: DropdownButtonFormField<String>(
        key: Key('driver-$name'),
        initialValue: selected,
        isExpanded: true,
        dropdownColor: KoraColors.elevated,
        decoration: onboardingInput(label).copyWith(errorText: server[name]),
        items: [
          for (final option in options)
            DropdownMenuItem(
              value: option,
              child: Text(names[option] ?? option),
            ),
        ],
        onChanged: busy
            ? null
            : (value) {
                edited(value);
                onChanged(value);
              },
        validator: (value) => value == null ? 'Elige una opción' : null,
      ),
    );

    Widget heading(String text) => Padding(
      padding: const EdgeInsets.only(top: 6, bottom: 14),
      child: Text(text, style: Theme.of(context).textTheme.titleMedium),
    );

    final year = DateTime.now().year;
    return Form(
      key: _form,
      autovalidateMode: _attempted
          ? AutovalidateMode.onUserInteraction
          : AutovalidateMode.disabled,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          if (snapshot.review.stage == ReviewStage.corrections &&
              snapshot.review.reason != null)
            OnboardingCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text(
                    'Corrige lo que pidió administración',
                    style: TextStyle(
                      color: KoraColors.pending,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                  const SizedBox(height: 8),
                  Text(snapshot.review.reason!),
                ],
              ),
            ),
          heading('Documento de identidad'),
          field(
            'legal_name',
            'Nombre completo',
            hint: 'Como aparece en tu documento',
            capitalization: TextCapitalization.words,
            check: (value) => value.length < 5 || !value.contains(' ')
                ? 'Escribe nombres y apellidos'
                : null,
          ),
          choice(
            'document_type',
            'Tipo de documento',
            snapshot.documentTypes,
            _documentType,
            (value) => setState(() => _documentType = value),
            names: const {
              'CC': 'Cédula de ciudadanía',
              'CE': 'Cédula de extranjería',
              'PPT': 'Permiso por protección temporal',
            },
          ),
          field(
            'document_number',
            'Número de documento',
            keyboard: TextInputType.visiblePassword,
            check: (value) => RegExp(r'^[A-Za-z0-9. -]{5,20}$').hasMatch(value)
                ? null
                : 'Escribe el número sin símbolos',
          ),
          heading('Licencia de conducción'),
          field(
            'license_number',
            'Número de licencia',
            keyboard: TextInputType.visiblePassword,
            check: (value) => RegExp(r'^[A-Za-z0-9. -]{5,25}$').hasMatch(value)
                ? null
                : 'Escribe el número sin símbolos',
          ),
          choice(
            'license_category',
            'Categoría',
            snapshot.licenseCategories,
            _licenseCategory,
            (value) => setState(() => _licenseCategory = value),
          ),
          field(
            'license_expires_on',
            'Fecha de vencimiento',
            hint: 'DD/MM/AAAA',
            keyboard: TextInputType.datetime,
            check: (value) {
              final date = parseBirthDate(value);
              if (date == null) return 'Escribe la fecha como DD/MM/AAAA';
              return date.isAfter(DateTime.now())
                  ? null
                  : 'La licencia debe estar vigente';
            },
          ),
          heading('Tu automóvil'),
          field(
            'vehicle_plate',
            'Placa',
            hint: 'ABC123',
            capitalization: TextCapitalization.characters,
            check: (value) =>
                RegExp(r'^[A-Za-z]{3}[ -]?[0-9]{3}$').hasMatch(value)
                ? null
                : 'Escribe tres letras y tres números',
          ),
          field(
            'vehicle_brand',
            'Marca',
            capitalization: TextCapitalization.words,
            check: (value) => value.length < 2 ? 'Escribe la marca' : null,
          ),
          field(
            'vehicle_model',
            'Línea o modelo',
            capitalization: TextCapitalization.words,
          ),
          field(
            'vehicle_year',
            'Año',
            keyboard: TextInputType.number,
            formatters: [
              FilteringTextInputFormatter.digitsOnly,
              LengthLimitingTextInputFormatter(4),
            ],
            check: (value) {
              final number = int.tryParse(value);
              return number == null || number < 1990 || number > year + 1
                  ? 'Escribe un año entre 1990 y ${year + 1}'
                  : null;
            },
          ),
          field(
            'vehicle_color',
            'Color',
            capitalization: TextCapitalization.sentences,
            check: (value) => value.length < 3 ? 'Escribe el color' : null,
          ),
          OnboardingCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Autorización para tratar estos datos',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                const SizedBox(height: 10),
                Text(
                  snapshot.authorization!.text,
                  key: const Key('driver-authorization-text'),
                  style: const TextStyle(color: KoraColors.muted),
                ),
                const SizedBox(height: 8),
                Text(
                  'Versión ${snapshot.authorization!.version}',
                  style: const TextStyle(color: KoraColors.muted, fontSize: 12),
                ),
              ],
            ),
          ),
          CheckboxListTile(
            key: const Key('driver-authorization'),
            contentPadding: EdgeInsets.zero,
            controlAffinity: ListTileControlAffinity.leading,
            value: _accepted,
            onChanged: busy
                ? null
                : (value) => setState(() => _accepted = value ?? false),
            title: const Text(
              'Leí y autorizo el tratamiento de estos datos para revisar mi solicitud.',
            ),
          ),
          if (_attempted && !_accepted)
            const Padding(
              padding: EdgeInsets.only(bottom: 12),
              child: Text(
                '!OJO! Confirma tu autorización para enviar la solicitud',
                key: Key('driver-authorization-error'),
                style: TextStyle(color: KoraColors.danger),
              ),
            ),
          if (busy)
            const OnboardingNotice(
              text: 'Enviando tu solicitud. La primera consulta puede tardar hasta un minuto.',
            ),
          if (state.failure != null) _error(state.failure!.message),
          const SizedBox(height: 8),
          FilledButton(
            key: const Key('driver-submit'),
            onPressed: busy ? null : () => _submit(snapshot),
            child: Text(busy ? 'Enviando…' : 'Enviar solicitud'),
          ),
          const OnboardingNotice(
            text: 'Solo se piden datos escritos: sin fotografías ni biometría. Una aprobación no habilita viajes en esta entrega.',
          ),
        ],
      ),
    );
  }
}
