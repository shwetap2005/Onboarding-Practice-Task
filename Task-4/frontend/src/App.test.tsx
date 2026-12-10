
import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import App from './App'

describe('Parquet Rule Tester', () => {
  it('renders the application heading', () => {
    render(<App />)

    expect(
      screen.getByRole('heading', { name: /parquet rule tester/i })
    ).toBeInTheDocument()
  })

  it('renders the upload button', () => {
    render(<App />)

    expect(
      screen.getByRole('button', { name: /upload file/i })
    ).toBeInTheDocument()
  })

    it('disables upload button when no file is selected', () => {
    render(<App />)

    expect(
        screen.getByRole('button', { name: /upload file/i })
    ).toBeDisabled()
    })

  it('displays original data after a successful upload', async () => {
    const mockResponse = {
      columns: ['variant_id', 'gene', 'quality_score'],
      total_rows: 2,
      data: [
        { variant_id: 'VAR001', gene: 'BRCA1', quality_score: 95 },
        { variant_id: 'VAR002', gene: 'TP53', quality_score: 88 },
      ],
    }

    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      json: async () => mockResponse,
    })

    vi.stubGlobal('fetch', fetchMock)

    render(<App />)

    const file = new File(['sample'], 'sample.parquet', {
      type: 'application/octet-stream',
    })

    fireEvent.change(screen.getByLabelText('Select a Parquet file'), {
      target: { files: [file] },
    })

    fireEvent.click(screen.getByRole('button', { name: /upload file/i }))

    await waitFor(() => {
      expect(screen.getByText('Total rows:')).toBeInTheDocument()
    })

    expect(screen.getByText('BRCA1')).toBeInTheDocument()

    vi.unstubAllGlobals()
  })
})
