import React from 'react';

export function DeadEndEmptyState() {
  return (
    <div className="empty-state">
      <h3>No projects active</h3>
      <p>There are no active projects to display in this organization.</p>
      {/* Anti-pattern: Dead-end empty state with no CTA button or link */}
    </div>
  );
}
