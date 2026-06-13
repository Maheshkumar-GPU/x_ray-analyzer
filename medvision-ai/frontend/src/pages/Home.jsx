import React, { useState } from 'react'
import UploadPanel from '../components/UploadPanel'
import ImageComparison from '../components/ImageComparison'
import MetricsPanel from '../components/MetricsPanel'
import ClassificationPanel from '../components/ClassificationPanel'
import AIAssistantPanel from '../components/AIAssistantPanel'
import ReportButton from '../components/ReportButton'
import { enhanceImages } from '../api/api'

export default function Home() {
  const [results, setResults] = useState([])
  const [activeIndex, setActiveIndex] = useState(0)
  const [isProcessing, setIsProcessing] = useState(false)
  const [error, setError] = useState('')

  const handleProcess = async (files) => {
    setIsProcessing(true)
    setError('')
    try {
      const data = await enhanceImages(files)
      setResults(data.results)
      setActiveIndex(0)
    } catch (err) {
      setError(
        err?.response?.data?.detail ||
          'Something went wrong while processing the images. Please check that the backend server is running.'
      )
    } finally {
      setIsProcessing(false)
    }
  }

  const activeResult = results[activeIndex]

  return (
    <div className="max-w-6xl mx-auto px-4 py-6 space-y-6">
      <UploadPanel onProcess={handleProcess} isProcessing={isProcessing} />

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 text-sm rounded-lg p-3">
          {error}
        </div>
      )}

      {results.length > 0 && (
        <div className="bg-white rounded-xl shadow p-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-semibold text-medblue-900">Results</h2>
            <ReportButton imageId={activeResult.id} />
          </div>

          {/* Image selector tabs */}
          {results.length > 1 && (
            <div className="flex flex-wrap gap-2 mb-4">
              {results.map((r, idx) => (
                <button
                  key={r.id}
                  onClick={() => setActiveIndex(idx)}
                  className={`text-xs px-3 py-1.5 rounded-full border transition-colors ${
                    idx === activeIndex
                      ? 'bg-medblue-600 text-white border-medblue-600'
                      : 'border-gray-200 text-gray-600 hover:bg-medblue-50'
                  }`}
                >
                  {r.original_filename}
                </button>
              ))}
            </div>
          )}

          <div className="grid md:grid-cols-3 gap-6">
            <div className="md:col-span-2 space-y-6">
              <ImageComparison
                originalUrl={activeResult.original_image_url}
                enhancedUrl={activeResult.enhanced_image_url}
              />
              <MetricsPanel metrics={activeResult.metrics} />
            </div>
            <div className="space-y-6">
              <ClassificationPanel classification={activeResult.classification} />
              <AIAssistantPanel result={activeResult} />
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
