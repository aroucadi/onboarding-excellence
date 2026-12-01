import React from 'react';

export function DisabledCTAEmptyState() {
  return (
    <div className="empty-state zero-data">
      <h3>No data available</h3>
      <p>Data will appear here after your first pipeline sync completes.</p>
      {/* Anti-pattern: Disabled button and dead link */}
      <button disabled className="btn-disabled">
        Create New Query (Disabled)
      </button>
      <a href="#" className="dead-link">
        Learn more
      </a>
    </div>
  );
}
