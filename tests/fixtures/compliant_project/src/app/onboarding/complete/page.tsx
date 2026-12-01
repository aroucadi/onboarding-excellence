import React from 'react';
import { useRouter } from 'next/navigation';
import { trackEvent } from '@/lib/telemetry';

export default function CompleteStepPage() {
  const router = useRouter();

  const handleFinishSetup = () => {
    trackEvent('setup_completed', {
      setup_type: 'template_sandbox',
      total_duration_ms: 45000,
    });
    router.push('/dashboard');
  };

  return (
    <div className="onboarding-step complete-container">
      <h2>Setup Complete!</h2>
      <p>Your developer environment has been initialized with sample datasets.</p>
      <button onClick={handleFinishSetup} className="btn-primary">
        Launch Live Dashboard
      </button>
    </div>
  );
}
