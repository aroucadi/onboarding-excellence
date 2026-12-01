import React, { useState } from 'react';
import { trackEvent } from '@/lib/telemetry';

export default function DashboardPage() {
  const [queryRan, setQueryRan] = useState(false);

  const handleRunQuery = () => {
    setQueryRan(true);
    trackEvent('aha_moment_reached', {
      aha_action_name: 'first_live_query',
      query_type: 'live_pipeline',
      execution_time_ms: 120,
    });
  };

  return (
    <div className="dashboard-container">
      <h1>Active Telemetry Dashboard</h1>
      {!queryRan ? (
        <div className="prompt-card">
          <p>Run your first live pipeline query to visualize metrics.</p>
          <button onClick={handleRunQuery} className="btn-primary">
            Run Pipeline Query
          </button>
        </div>
      ) : (
        <div className="results-card">
          <p>Query executed in 120ms. Latency graphs active.</p>
        </div>
      )}
    </div>
  );
}
