import React from 'react'

export default function ClassificationPanel({ classification }) {
  if (!classification) return null

  const isAbnormal = classification.label === 'Possible Abnormality'
  const confidencePct = (classification.confidence * 100).toFixed(1)

  return (
    <div>
      <h3 className="font-semibold text-medblue-900 mb-2">AI Screening Result</h3>
      <div
        className={`rounded-lg p-4 flex items-center justify-between ${
          isAbnormal ? 'bg-red-50 border border-red-200' : 'bg-green-50 border border-green-200'
        }`}
      >
        <div>
          <p
            className={`text-lg font-bold ${
              isAbnormal ? 'text-red-700' : 'text-green-700'
            }`}
          >
            {classification.label}
          </p>
          <p className="text-xs text-gray-500">Confidence Score</p>
        </div>
        <div className="text-right">
          <p className={`text-2xl font-extrabold ${isAbnormal ? 'text-red-700' : 'text-green-700'}`}>
            {confidencePct}%
          </p>
        </div>
      </div>
    </div>
  )
}
