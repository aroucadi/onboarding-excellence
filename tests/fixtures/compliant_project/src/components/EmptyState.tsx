import React from 'react';

interface EmptyStateProps {
  onAction?: () => void;
  title?: string;
  description?: string;
}

export function EmptyState({
  onAction,
  title = 'No active telemetry data',
  description = 'You have not streamed any events to this cluster yet.',
}: EmptyStateProps) {
  return (
    <div className="empty-state-card text-center p-8">
      <div className="empty-state-icon">📊</div>
      <h3 className="empty-state-title text-xl font-bold">{title}</h3>
      <p className="empty-state-description text-gray-500 mb-4">{description}</p>
      <button
        onClick={onAction || (() => console.log('Action triggered'))}
        className="btn btn-primary px-4 py-2 bg-blue-600 text-white rounded"
      >
        Create Your First Stream
      </button>
    </div>
  );
}
