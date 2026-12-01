import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { trackEvent } from '@/lib/telemetry';

export default function WelcomePage() {
  const router = useRouter();

  useEffect(() => {
    trackEvent('onboarding_started', {
      flow_id: 'welcome_v1',
      entry_point: 'signup_form',
      is_new_user: true,
    });
  }, []);

  const handleStart = () => {
    router.push('/onboarding/setup');
  };

  return (
    <div className="onboarding-step welcome-container">
      <h1>Welcome to VelocityApp</h1>
      <p>Configure your telemetry pipeline in under 3 minutes.</p>
      <button onClick={handleStart} className="btn-primary">
        Start Quick Setup
      </button>
    </div>
  );
}
