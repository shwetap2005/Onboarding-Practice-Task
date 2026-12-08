
import { useCallback, useEffect, useState } from 'react';
import QueueSidebar from './components/QueueSidebar';
import {
  getQueueCounts,
  type QueueCounts,
} from './services/queue-counts.service';
import './App.css';

const emptyCounts: QueueCounts = {
  nbs: 0,
  blueprint_wes: 0,
  issue_qc: 0,
  unlocked: 0,
};

function App() {
  const [counts, setCounts] = useState<QueueCounts | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  const loadCounts = useCallback(async () => {
    setLoading(true);
    setError(false);

    try {
      const data = await getQueueCounts();
      setCounts(data);
    } catch {
      setCounts(null);
      setError(true);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadCounts();
  }, [loadCounts]);

  const displayedCounts = loading
    ? {
        nbs: null,
        blueprint_wes: null,
        issue_qc: null,
        unlocked: null,
      }
    : counts ?? {
        nbs: null,
        blueprint_wes: null,
        issue_qc: null,
        unlocked: null,
      };

  return (
    <div className="app-layout">
      <QueueSidebar counts={displayedCounts} />

      <main className="main-content">
        <header className="page-header">
          <div>
            <h1>Queue Dashboard</h1>
            <p>Overview of cases across all review queues.</p>
          </div>

          <button
            className="refresh-button"
            onClick={() => void loadCounts()}
            disabled={loading}
          >
            {loading ? 'Refreshing...' : 'Refresh'}
          </button>
        </header>

        {error && (
          <p className="error-message">Couldn't load counts</p>
        )}

        <section className="dashboard-content">
          <h2>Queue Overview</h2>
          <p>Select a queue from the sidebar to view its cases.</p>
        </section>
      </main>
    </div>
  );
}

export default App;
