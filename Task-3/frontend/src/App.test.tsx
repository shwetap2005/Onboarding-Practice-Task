import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, it, expect, vi, beforeEach } from 'vitest';
import App from './App';
import { getQueueCounts } from './services/queue-counts.service';

vi.mock('./services/queue-counts.service', () => ({
  getQueueCounts: vi.fn(),
}));

const mockedGetQueueCounts = vi.mocked(getQueueCounts);

describe('App', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("F4: displays an error when the API request fails", async () => {
    mockedGetQueueCounts.mockRejectedValueOnce(
      new Error('Failed to load queue counts'),
    );

    render(<App />);

    expect(
      await screen.findByText("Couldn't load counts"),
    ).toBeInTheDocument();

    expect(mockedGetQueueCounts).toHaveBeenCalledTimes(1);
  });

  it('F5: refreshes and displays updated queue counts', async () => {
    const user = userEvent.setup();

    mockedGetQueueCounts
      .mockResolvedValueOnce({
        nbs: 7,
        blueprint_wes: 7,
        issue_qc: 9,
        unlocked: 9,
      })
      .mockResolvedValueOnce({
        nbs: 10,
        blueprint_wes: 12,
        issue_qc: 5,
        unlocked: 14,
      });

    render(<App />);

    // Wait for the initial API response.
    await waitFor(() => {
      expect(screen.getByText('Refresh')).toBeInTheDocument();
    });

    expect(screen.getAllByText('7')).toHaveLength(2);
    expect(screen.getAllByText('9')).toHaveLength(2);

    // Click Refresh to fetch updated counts.
    await user.click(screen.getByRole('button', { name: 'Refresh' }));

    await waitFor(() => {
      expect(mockedGetQueueCounts).toHaveBeenCalledTimes(2);
    });

    expect(screen.getByText('10')).toBeInTheDocument();
    expect(screen.getByText('12')).toBeInTheDocument();
    expect(screen.getByText('5')).toBeInTheDocument();
    expect(screen.getByText('14')).toBeInTheDocument();
  });
});
