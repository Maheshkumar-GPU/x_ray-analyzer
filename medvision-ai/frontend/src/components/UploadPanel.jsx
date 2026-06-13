import React, { useState, useRef } from 'react'

const MAX_FILES = 20

export default function UploadPanel({ onProcess, isProcessing }) {
  const [selectedFiles, setSelectedFiles] = useState([])
  const [error, setError] = useState('')
  const inputRef = useRef(null)

  const handleFiles = (fileList) => {
    const files = Array.from(fileList)

    if (files.length > MAX_FILES) {
      setError(`You can upload a maximum of ${MAX_FILES} images at once.`)
      return
    }

    setError('')
    setSelectedFiles(files)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    handleFiles(e.dataTransfer.files)
  }

  const handleSubmit = () => {
    if (selectedFiles.length === 0) {
      setError('Please select at least one X-ray image.')
      return
    }
    onProcess(selectedFiles)
  }

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="text-xl font-semibold text-medblue-900 mb-2">
        Upload X-ray Images
      </h2>
      <p className="text-sm text-gray-500 mb-4">
        Upload up to {MAX_FILES} portable X-ray images (PNG/JPG). Each image
        will be enhanced, scored, and screened by the AI model.
      </p>

      <div
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
        onClick={() => inputRef.current?.click()}
        className="border-2 border-dashed border-medblue-200 rounded-lg p-8 text-center cursor-pointer hover:border-medblue-500 transition-colors"
      >
        <p className="text-medblue-700 font-medium">
          Drag &amp; drop images here, or click to browse
        </p>
        <p className="text-xs text-gray-400 mt-1">
          {selectedFiles.length > 0
            ? `${selectedFiles.length} file(s) selected`
            : 'No files selected'}
        </p>
        <input
          ref={inputRef}
          type="file"
          accept="image/*"
          multiple
          className="hidden"
          onChange={(e) => handleFiles(e.target.files)}
        />
      </div>

      {selectedFiles.length > 0 && (
        <div className="mt-4 grid grid-cols-4 sm:grid-cols-6 gap-2">
          {selectedFiles.map((file, idx) => (
            <div key={idx} className="text-xs text-gray-600 truncate bg-gray-50 rounded p-1 text-center">
              {file.name}
            </div>
          ))}
        </div>
      )}

      {error && <p className="text-sm text-red-600 mt-3">{error}</p>}

      <button
        onClick={handleSubmit}
        disabled={isProcessing}
        className="mt-5 w-full bg-medblue-600 hover:bg-medblue-700 disabled:bg-gray-400 text-white font-medium py-2.5 rounded-lg transition-colors"
      >
        {isProcessing ? 'Processing...' : 'Enhance & Screen Images'}
      </button>
    </div>
  )
}
