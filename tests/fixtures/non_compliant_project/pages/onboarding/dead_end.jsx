import React from 'react';

export default function DeadEndStep() {
  return (
    <div className="onboarding-step dead-end-container">
      <h2>Account Verification Pending</h2>
      <p>
        Your account is pending review by an organization administrator.
        Please wait up to 48 hours for an email confirmation. Do not close this browser window.
      </p>
      {/* Anti-pattern: No button, no outbound link, no form submission, no forward progress */}
    </div>
  );
}
