
export interface QueueCounts {
  nbs: number;
  blueprint_wes: number;
  issue_qc: number;
  unlocked: number;
}

const API_URL = 'http://localhost:8000/cases/queue-counts';

export async function getQueueCounts(): Promise<QueueCounts> {
  const response = await fetch(API_URL);

  if (!response.ok) {
    throw new Error('Failed to load queue counts');
  }

  return response.json() as Promise<QueueCounts>;
}
