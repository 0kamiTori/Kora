import type { EntityId, ISODateString } from '../../shared/types/common.types';

/** Perfil que la persona indicó al registrarse en la app. No es una aprobación. */
export type AccountIntent = 'passenger' | 'driver';

/** Cuenta creada desde la app móvil. El backend ya entrega el contacto enmascarado. */
export interface AppAccount {
  id: EntityId;
  displayName: string;
  /** `null` cuando el rol de quien consulta no debe ver datos de contacto. */
  emailMasked: string | null;
  phoneMasked: string | null;
  intent: AccountIntent;
  roles: string[];
  createdAt: ISODateString;
}

export interface AppAccountsResponse {
  /** `false` si la base todavía no tiene las tablas de la API de la app. */
  connected: boolean;
  /** Qué cuentas incluye la respuesta según el rol de quien consulta. */
  scope: 'all' | 'drivers_only' | 'none';
  items: AppAccount[];
}

export const INTENT_LABELS: Readonly<Record<AccountIntent, string>> = {
  passenger: 'Pasajera',
  driver: 'Quiere conducir',
};
