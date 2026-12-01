import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { trackEvent } from '@/lib/telemetry';

export default function SetupStepPage() {
  const router = useRouter();
  const [workspaceName, setWorkspaceName] = useState('My Workspace');

  const handleCompleteStep = (e: React.FormEvent) => {
    e.preventDefault();
    trackEvent('onboarding_step_completed', {
      step_index: 1,
      step_name: 'workspace_setup',
      total_steps: 2,
    });
    router.push('/onboarding/complete');
  };

  return (
    <div className="onboarding-step setup-container">
      <h2>Step 1: Name Your Workspace</h2>
      <form onSubmit={handleCompleteStep}>
        <input
          type="text"
          value={workspaceName}
          onChange={(e) => setWorkspaceName(e.target.value)}
          placeholder="Workspace Name"
        />
        <button type="submit" className="btn-primary">
          Continue to Configuration
        </button>
      </form>
    </div>
  );
}
