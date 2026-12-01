import React from 'react';
import { trackEvent } from '@/lib/telemetry';

interface ExitModalProps {
  isOpen: boolean;
  onClose: () => void;
  currentStep: string;
}

export function ExitSurveyModal({ isOpen, onClose, currentStep }: ExitModalProps) {
  if (!isOpen) return null;

  const handleAbandon = (reason: string) => {
    trackEvent('onboarding_abandoned', {
      abandoned_at_step_name: currentStep,
      abandon_reason: reason,
      time_spent_total_ms: 120000,
    });
    onClose();
  };

  return (
    <div className="modal-backdrop">
      <div className="modal-content">
        <h3>Leaving so soon?</h3>
        <p>Your setup progress will be saved automatically.</p>
        <button onClick={() => handleAbandon('explicit_dismiss')} className="btn-secondary">
          Exit Onboarding
        </button>
      </div>
    </div>
  );
}
