/**
 * Application configuration loaded from environment variables.
 */
export const config = {
  apiUrl: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  geminiApiKey: import.meta.env.VITE_GEMINI_API_KEY || '',
};

export function validateConfig() {
  if (!config.geminiApiKey) {
    console.warn('[config] VITE_GEMINI_API_KEY not set — AI analyst will not work');
  }
}
