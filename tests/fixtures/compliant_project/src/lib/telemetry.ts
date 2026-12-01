export interface TelemetryProps {
  [key: string]: string | number | boolean | null | undefined;
}

export function trackEvent(eventName: string, properties?: TelemetryProps): void {
  if (typeof window !== 'undefined' && (window as any).analytics) {
    (window as any).analytics.track(eventName, properties);
  } else {
    console.log(`[Telemetry] ${eventName}`, properties);
  }
}
