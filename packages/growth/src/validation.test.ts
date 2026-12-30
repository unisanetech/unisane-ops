import { describe, expect, it } from 'vitest';
import { growthCapabilityFactSchema } from './capabilities/contracts.js';
import { marketingExecutionContextSchema } from './marketing/schema/execution-context.js';

describe('Growth validation', () => {
  it('rejects oversized execution surface lists without reading an entry', async () => {
    const surfaces = growthCapabilityFactSchema.shape.executionSurfaces;
    const excess = ['cli', 'mcp', 'console', 'cli'];
    Object.defineProperty(excess, 0, {
      get() {
        throw new Error('A rejected entry was visited');
      },
    });
    for (const result of [surfaces.safeParse(excess), await surfaces.safeParseAsync(excess)]) {
      expect(result.success).toBe(false);
      expect(result.error?.issues.map(({ code }) => code)).toEqual(['too_big']);
    }
    expect(surfaces.parse(['cli', 'mcp', 'console'])).toEqual(['cli', 'mcp', 'console']);
    expect(surfaces.safeParse(['unknown']).success).toBe(false);
  });

  it('preserves nested provider and environment defaults when optional config is omitted', () => {
    const config = marketingExecutionContextSchema.parse({
      version: 1,
      platformId: 'stationery',
      appId: 'web',
      environments: { preview: {} },
    });
    expect(config.environments.preview?.production).toBe(false);
    expect(config.providers.googleAds.state).toBe('selected');
    expect(config.providers.googleAds.googleSearchDefaults.targetGoogleSearch).toBe(true);
    expect(config.paths.sourceRoots).toEqual(['src']);
    expect(config.attributionStore.freshnessWarningDays).toBe(7);
  });
});
