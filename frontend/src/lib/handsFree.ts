export type AutoStartMicInput = {
  autoListen: boolean;
  tourOpen: boolean;
  onPhone: boolean;
  alreadyAttempted: boolean;
  micActive: boolean;
};

/**
 * Decide whether the HUD should automatically open the microphone on mount or
 * when returning from the onboarding tour. Uses `alreadyAttempted` so a manual
 * mute/stop by the user is respected for the rest of the session.
 */
export function shouldAutoStartMic({
  autoListen,
  tourOpen,
  onPhone,
  alreadyAttempted,
  micActive,
}: AutoStartMicInput): boolean {
  if (!autoListen) return false;
  if (tourOpen || onPhone || alreadyAttempted || micActive) return false;
  return true;
}

/**
 * Standby hint shown in the empty transcript area so new users know how to
 * talk either by hotkey/orb or with Hands-free enabled.
 */
export function transcriptStandbyHint(autoListen: boolean, wakeWord: boolean): string {
  if (autoListen) {
    return wakeWord
      ? 'Mãos livres ligado — diga “Gemino” e fale. Você também pode apertar Espaço ou digitar abaixo.'
      : 'Hands-free is on — speak anytime without pressing Space. You can also type below.';
  }
  return 'Aperte Espaço, toque no núcleo ou ative Mãos livres para falar. Você também pode digitar abaixo.';
}
