
import './QueueSidebar.css';

interface QueueSidebarProps {
  counts: {
    nbs: number | null;
    blueprint_wes: number | null;
    issue_qc: number | null;
    unlocked: number | null;
  };
}

const queueItems = [
  { label: 'NBS Queue', key: 'nbs' },
  { label: 'Blueprint/WES', key: 'blueprint_wes' },
  { label: 'Issue/QC Queue', key: 'issue_qc' },
  { label: 'Unlocked Queue', key: 'unlocked' },
] as const;

function QueueSidebar({ counts }: QueueSidebarProps) {
  return (
    <aside className="sidebar">
      <h2 className="sidebar-title">Case Review</h2>

      <nav>
        {queueItems.map((item) => (
          <div className="queue-item" key={item.key}>
            <span>{item.label}</span>

            <span className="queue-badge">
                {counts[item.key] === null ? '…' : counts[item.key]}
            </span>
          </div>
        ))}
      </nav>
    </aside>
  );
}

export default QueueSidebar;
