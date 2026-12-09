
import { render, screen, within } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import QueueSidebar from './QueueSidebar';

describe('QueueSidebar', () => {
  const sampleCounts = {
    nbs: 7,
    blueprint_wes: 7,
    issue_qc: 9,
    unlocked: 9,
  };

  it('F1: displays all four queue names', () => {
    render(<QueueSidebar counts={sampleCounts} />);

    expect(screen.getByText('NBS Queue')).toBeInTheDocument();
    expect(screen.getByText('Blueprint/WES')).toBeInTheDocument();
    expect(screen.getByText('Issue/QC Queue')).toBeInTheDocument();
    expect(screen.getByText('Unlocked Queue')).toBeInTheDocument();
  });

  it('F2: displays the correct queue counts', () => {
    render(<QueueSidebar counts={sampleCounts} />);

    const badges = document.querySelectorAll('.queue-badge');

    expect(badges).toHaveLength(4);
    expect(badges[0]).toHaveTextContent('7');
    expect(badges[1]).toHaveTextContent('7');
    expect(badges[2]).toHaveTextContent('9');
    expect(badges[3]).toHaveTextContent('9');
  });

  it('F3: displays ellipsis when counts are loading', () => {
    const loadingCounts = {
      nbs: null,
      blueprint_wes: null,
      issue_qc: null,
      unlocked: null,
    };

    render(<QueueSidebar counts={loadingCounts} />);

    const badges = document.querySelectorAll('.queue-badge');

    expect(badges).toHaveLength(4);
    badges.forEach((badge) => {
      expect(badge).toHaveTextContent('…');
    });
  });

  it('F6: displays queues in the correct order', () => {
    render(<QueueSidebar counts={sampleCounts} />);

    const nav = screen.getByRole('navigation');
    const queueNames = within(nav)
      .getAllByText(/Queue|Blueprint\/WES/)
      .map((element) => element.textContent);

    expect(queueNames).toEqual([
      'NBS Queue',
      'Blueprint/WES',
      'Issue/QC Queue',
      'Unlocked Queue',
    ]);
  });
});
