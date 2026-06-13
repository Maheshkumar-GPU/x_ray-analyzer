import React, { useState } from 'react'
import { explainResults } from '../api/api'

export default function AIAssistantPanel({ result }) {
  const [explanation, setExplanation] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleExplain = async () => {
    setLoading(true)
    setError('')
    try {
      const data = await explainResults(result.id, result.metrics, result.classification)
      setExplanation(data)
    } catch (err) {
      setError('Could not load AI explanation. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="bg-medblue-50 rounded-xl p-4">
      <div className="flex items-center justify-between mb-2">
        <h3 className="font-semibold text-medblue-900">AI Assistant</h3>
        <button
          onClick={handleExplain}
          disabled={loading}
          className="text-xs px-3 py-1.5 rounded-full bg-medblue-600 text-white hover:bg-medblue-700 disabled:bg-gray-400"
        >
          {loading ? 'Thinking...' : 'Explain Results'}
        </button>
      </div>

      {error && <p className="text-sm text-red-600">{error}</p>}

      {explanation && (
        <div className="space-y-3 text-sm text-gray-700">
          <div>
            <p className="font-medium text-medblue-800 mb-1">Enhancement Quality</p>
            <p>{explanation.enhancement_explanation}</p>
          </div>
          <div>
            <p className="font-medium text-medblue-800 mb-1">Screening Result</p>
            <p>{explanation.classification_explanation}</p>
          </div>
          <div className="bg-yellow-50 border border-yellow-200 rounded-md p-2 text-xs text-yellow-800">
            ⚠ {explanation.disclaimer}
          </div>
        </div>
      )}

      {!explanation && !loading && (
        <p className="text-xs text-gray-500">
          Click "Explain Results" for a plain-language summary of the
          enhancement quality and AI screening result.
        </p>
      )}
    </div>
  )
}
