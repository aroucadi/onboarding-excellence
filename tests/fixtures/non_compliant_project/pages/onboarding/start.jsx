import React from 'react';

export default function StartPage() {
  const handleProceed = () => {
    window.location.href = '/onboarding/step2';
  };

  return (
    <div className="onboarding-step start-screen">
      <h1>Welcome to DefectiveApp</h1>
      <p>Click below to begin.</p>
      {/* Uninstrumented: Missing onboarding_started event */}
      <button onClick={handleProceed} className="btn">
        Begin
      </button>
    </div>
  );
}
