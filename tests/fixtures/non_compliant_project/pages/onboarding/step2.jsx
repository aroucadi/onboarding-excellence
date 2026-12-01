import React, { useState } from 'react';

export default function Step2Page() {
  const [teamName, setTeamName] = useState('');

  const handleNext = () => {
    // Uninstrumented: No onboarding_step_completed telemetry
    window.location.href = '/onboarding/dead_end';
  };

  return (
    <div className="onboarding-step step-two">
      <h2>Step 2: Enter Organization Name</h2>
      <input
        type="text"
        value={teamName}
        onChange={(e) => setTeamName(e.target.value)}
      />
      <button onClick={handleNext}>Next Step</button>
    </div>
  );
}
