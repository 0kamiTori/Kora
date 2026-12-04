import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/theme/premium_theme.dart';
import '../onboarding/onboarding_widgets.dart';
import 'session_controller.dart';

class LoginPage extends ConsumerStatefulWidget {
  const LoginPage({super.key});
  @override
  ConsumerState<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends ConsumerState<LoginPage> {
  final _form = GlobalKey<FormState>();
  final _email = TextEditingController();
  final _password = TextEditingController();
  bool _obscure = true;
  bool _attempted = false;

  @override
  void dispose() {
    _email.dispose();
    _password.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    setState(() => _attempted = true);
    if (!(_form.currentState?.validate() ?? false)) return;
    FocusScope.of(context).unfocus();
    final opened = await ref
        .read(sessionControllerProvider.notifier)
        .signIn(_email.text, _password.text);
    if (!mounted) return;
    // The password leaves the screen as soon as the attempt ends.
    _password.clear();
    if (opened) context.go('/profile');
  }

  @override
  Widget build(BuildContext context) {
    final session = ref.watch(sessionControllerProvider);
    final busy = session.busy;
    void edited(_) =>
        ref.read(sessionControllerProvider.notifier).clearFailure();
    return OnboardingLayout(
      eyebrow: 'De vuelta',
      title: 'Qué bueno\nverte de nuevo.',
      description: 'Ingresa con el correo y la contraseña con los que creaste tu cuenta.',
      children: [
        if (session.status == SessionStatus.signedIn)
          OnboardingCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Ya ingresaste',
                  key: const Key('login-already'),
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                const SizedBox(height: 12),
                Text('Tu sesión está abierta como ${session.account!.name}.'),
                const SizedBox(height: 16),
                TextButton(
                  onPressed: () => context.go('/profile'),
                  child: const Text('Ir a mi perfil'),
                ),
              ],
            ),
          )
        else
          Form(
            key: _form,
            autovalidateMode: _attempted
                ? AutovalidateMode.onUserInteraction
                : AutovalidateMode.disabled,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Padding(
                  padding: const EdgeInsets.only(bottom: 18),
                  child: TextFormField(
                    key: const Key('login-email'),
                    controller: _email,
                    enabled: !busy,
                    onChanged: edited,
                    keyboardType: TextInputType.emailAddress,
                    textInputAction: TextInputAction.next,
                    autocorrect: false,
                    enableSuggestions: false,
                    autofillHints: const [AutofillHints.username],
                    decoration: onboardingInput('Correo'),
                    validator: (value) => (value ?? '').trim().isEmpty
                        ? 'Escribe tu correo'
                        : null,
                  ),
                ),
                Padding(
                  padding: const EdgeInsets.only(bottom: 18),
                  child: TextFormField(
                    key: const Key('login-password'),
                    controller: _password,
                    enabled: !busy,
                    onChanged: edited,
                    obscureText: _obscure,
                    autocorrect: false,
                    enableSuggestions: false,
                    textInputAction: TextInputAction.done,
                    autofillHints: const [AutofillHints.password],
                    onFieldSubmitted: (_) => busy ? null : _submit(),
                    decoration: onboardingInput('Contraseña').copyWith(
                      suffixIcon: IconButton(
                        tooltip: _obscure
                            ? 'Mostrar contraseña'
                            : 'Ocultar contraseña',
                        icon: Icon(
                          _obscure
                              ? Icons.visibility_outlined
                              : Icons.visibility_off_outlined,
                        ),
                        onPressed: () => setState(() => _obscure = !_obscure),
                      ),
                    ),
                    validator: (value) =>
                        (value ?? '').isEmpty ? 'Escribe tu contraseña' : null,
                  ),
                ),
                if (busy)
                  const OnboardingNotice(
                    text: 'Comprobando tus datos. La primera consulta puede tardar hasta un minuto.',
                  ),
                if (session.failure != null)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: Semantics(
                      liveRegion: true,
                      child: Text(
                        session.failure!.message,
                        key: const Key('login-error'),
                        style: const TextStyle(color: KoraColors.danger),
                      ),
                    ),
                  ),
                const SizedBox(height: 12),
                FilledButton(
                  key: const Key('login-submit'),
                  onPressed: busy ? null : _submit,
                  child: Text(busy ? 'Ingresando…' : 'Ingresar'),
                ),
                const SizedBox(height: 12),
                TextButton(
                  onPressed: busy
                      ? null
                      : () => context.pushReplacement('/profile/register'),
                  child: const Text('Aún no tengo cuenta'),
                ),
                const SizedBox(height: 8),
                const OnboardingNotice(
                  text: 'Si olvidaste tu contraseña, escribe al contacto del piloto: todavía no se puede cambiar desde la aplicación.',
                ),
              ],
            ),
          ),
      ],
    );
  }
}
