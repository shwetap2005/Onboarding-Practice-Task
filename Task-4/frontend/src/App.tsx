
import { useState } from 'react'
import './App.css'

type Row = Record<string, string | number | boolean | null>

type DataResponse = {
  columns: string[]
  total_rows: number
  data: Row[]
}

function App() {
  const [file, setFile] = useState<File | null>(null)
  const [originalData, setOriginalData] = useState<DataResponse | null>(null)
  const [resultData, setResultData] = useState<DataResponse | null>(null)

  const [ruleType, setRuleType] = useState('filter')
  const [threshold, setThreshold] = useState('80')
  const [oldName, setOldName] = useState('gene')
  const [newName, setNewName] = useState('gene_name')

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  const API_URL = 'http://localhost:8000'

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a Parquet file first.')
      return
    }

    setLoading(true)
    setError('')
    setMessage('')
    setOriginalData(null)
    setResultData(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch(`${API_URL}/upload`, {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Upload failed.')
      }

      setOriginalData(data)
      setMessage('File uploaded successfully!')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  const createRuleFormData = () => {
    const formData = new FormData()

    if (!file) {
      throw new Error('Please upload a file first.')
    }

    formData.append('file', file)
    formData.append('rule_type', ruleType)

    if (ruleType === 'filter') {
      formData.append('threshold', threshold)
    } else {
      formData.append('old_name', oldName)
      formData.append('new_name', newName)
    }

    return formData
  }

  const handleApplyRule = async () => {
    if (!originalData || !file) {
      setError('Please upload a Parquet file first.')
      return
    }

    setLoading(true)
    setError('')
    setMessage('')

    try {
      const response = await fetch(`${API_URL}/apply-rule`, {
        method: 'POST',
        body: createRuleFormData(),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Unable to apply rule.')
      }

      setResultData(data)
      setMessage('Rule applied successfully!')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = async () => {
    if (!originalData || !file) {
      setError('Please upload a file and apply a rule first.')
      return
    }

    setLoading(true)
    setError('')
    setMessage('')

    try {
      const response = await fetch(`${API_URL}/download`, {
        method: 'POST',
        body: createRuleFormData(),
      })

      if (!response.ok) {
        const data = await response.json()
        throw new Error(data.detail || 'Download failed.')
      }

      const blob = await response.blob()
      const url = window.URL.createObjectURL(blob)

      const link = document.createElement('a')
      link.href = url
      link.download = 'transformed.parquet'
      document.body.appendChild(link)
      link.click()
      link.remove()

      window.URL.revokeObjectURL(url)

      setMessage('Transformed Parquet file downloaded!')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Download failed.')
    } finally {
      setLoading(false)
    }
  }

  const renderTable = (data: DataResponse) => (
    <div className="table-container">
      <table>
        <thead>
          <tr>
            {data.columns.map((column) => (
              <th key={column}>{column}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.data.map((row, index) => (
            <tr key={index}>
              {data.columns.map((column) => (
                <td key={column}>{row[column] === null ? '—' : row[column]}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )

  return (
    <main className="app">
      <header className="header">
        <div>
          <h1>Parquet Rule Tester</h1>
          <p>Upload, transform and download your Parquet datasets.</p>
        </div>
        <span className="status">API Integration</span>
      </header>

      <section className="panel">
        <h2>1. Upload Parquet File</h2>
        <p>Select a .parquet file to get started.</p>

        <div className="upload-area">
          <input
            type="file"
            accept=".parquet, .txt"
            aria-label="Select a Parquet file"
            onChange={(event) => {
              setFile(event.target.files?.[0] ?? null)
              setOriginalData(null)
              setResultData(null)
              setError('')
              setMessage('')
            }}
          />

          <button onClick={handleUpload} disabled={loading || !file}>
            {loading ? 'Please wait...' : 'Upload File'}
          </button>
        </div>

        {file && <p className="file-name">Selected: {file.name}</p>}
      </section>

      {originalData && (
        <section className="panel">
          <h2>2. Original Data Preview</h2>
          <p className="summary">
            Total rows: <strong>{originalData.total_rows}</strong>
          </p>
          {renderTable(originalData)}
        </section>
      )}

      {originalData && (
        <section className="panel">
          <h2>3. Apply Transformation Rule</h2>

          <label htmlFor="rule">Select Rule</label>
          <select
            id="rule"
            value={ruleType}
            onChange={(event) => {
              setRuleType(event.target.value)
              setResultData(null)
              setError('')
            }}
          >
            <option value="filter">Filter by Quality Score</option>
            <option value="rename">Rename Column</option>
          </select>

          {ruleType === 'filter' ? (
            <div className="rule-fields">
              <label htmlFor="threshold">Minimum Quality Score</label>
              <input
                id="threshold"
                type="number"
                value={threshold}
                onChange={(event) => setThreshold(event.target.value)}
              />
            </div>
          ) : (
            <div className="rule-fields">
              <label htmlFor="oldName">Existing Column Name</label>
              <input
                id="oldName"
                value={oldName}
                onChange={(event) => setOldName(event.target.value)}
              />

              <label htmlFor="newName">New Column Name</label>
              <input
                id="newName"
                value={newName}
                onChange={(event) => setNewName(event.target.value)}
              />
            </div>
          )}

          <button onClick={handleApplyRule} disabled={loading}>
            Apply Rule
          </button>
        </section>
      )}

      {resultData && (
        <section className="panel">
          <h2>4. Transformed Data Preview</h2>
          <p className="summary">
            Result rows: <strong>{resultData.total_rows}</strong>
          </p>

          {renderTable(resultData)}

          <button onClick={handleDownload} disabled={loading}>
            Download Transformed Parquet
          </button>
        </section>
      )}

      {message && <p className="success">{message}</p>}
      {error && <p className="error">{error}</p>}
    </main>
  )
}

export default App
