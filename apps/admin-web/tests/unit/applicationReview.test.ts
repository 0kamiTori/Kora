import { describe, expect, it } from 'vitest';
import {
  applicationBadge,
  decisionMessage,
  isFinalRejection,
} from '../../src/features/driver-applications/application.types';

describe('driver application decisions', () => {
  it('offers only the next available appeal', () => {
    expect(decisionMessage({ status: 'rejected', appealsUsed: 0 })).toContain('primera apelación');
    expect(decisionMessage({ status: 'rejected', appealsUsed: 1 })).toContain('segunda y última');
  });

  it('distinguishes the last pending appeal from the final rejection', () => {
    const pending = { status: 'appeal_pending', appealsUsed: 2 } as const;
    expect(isFinalRejection(pending)).toBe(false);
    expect(applicationBadge(pending).label).toBe('Apelación por revisar');
    const rejected = { status: 'rejected', appealsUsed: 2 } as const;
    expect(applicationBadge(rejected).label).toBe('Rechazo definitivo');
    expect(decisionMessage(rejected)).toContain('30 días');
    expect(decisionMessage({ status: 'approved', appealsUsed: 2 })).toBe('Aprobada.');
  });
});
