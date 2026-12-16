/**
 * A simple feature flag client that evaluates flags from a local, in-memory
 * configuration object. Supports:
 *  - Global on/off toggles
 *  - Percentage-based rollouts (deterministic per user via hashing)
 *  - Per-user overrides that take precedence over rollout percentage
 */

export interface FlagConfig {
  /** Master switch; if false, the flag is always disabled regardless of other settings. */
  enabled: boolean;
  /** Percentage (0-100) of users who should see the flag enabled. Defaults to 100. */
  rolloutPercentage?: number;
  /** Explicit per-user overrides, keyed by user id, taking precedence over rollout logic. */
  userOverrides?: Record<string, boolean>;
}

export type FlagsConfig = Record<string, FlagConfig>;

export class FeatureFlagClient {
  constructor(private readonly config: FlagsConfig) {}

  /**
   * Determines whether a flag is enabled, optionally for a specific user.
   * Evaluation order: master switch -> user override -> rollout percentage.
   */
  isEnabled(flagName: string, userId?: string): boolean {
    const flag = this.config[flagName];
    if (!flag || !flag.enabled) return false;

    if (userId && flag.userOverrides && userId in flag.userOverrides) {
      return flag.userOverrides[userId];
    }

    const rollout = flag.rolloutPercentage ?? 100;
    if (rollout >= 100) return true;
    if (rollout <= 0) return false;

    // Without a stable user id, percentage rollout can't be applied deterministically.
    if (!userId) return false;

    const bucket = this.hashToBucket(`${flagName}:${userId}`);
    return bucket < rollout;
  }

  /**
   * Hashes a string into a stable bucket in the range [0, 100), ensuring the
   * same user always lands in the same bucket for a given flag.
   */
  private hashToBucket(input: string): number {
    let hash = 0;
    for (let i = 0; i < input.length; i++) {
      hash = (hash << 5) - hash + input.charCodeAt(i);
      hash |= 0; // force 32-bit integer
    }
    return Math.abs(hash) % 100;
  }
}
