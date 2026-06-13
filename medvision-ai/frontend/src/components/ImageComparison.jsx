import React, { useState } from 'react'
import { resolveImageUrl } from '../api/api'

export default function ImageComparison({ originalUrl, enhancedUrl }) {
  const [zoom, setZoom] = useState(false)

  return (
    <div>
      <div className="flex items-center justify-between mb-2">
        <h3 className="font-semibold text-medblue-900">Image Comparison</h3>
        <button
          onClick={() => setZoom((z) => !z)}
          className="text-xs px-3 py-1 rounded-full border border-medblue-300 text-medblue-700 hover:bg-medblue-50"
        >
          {zoom ? 'Disable Zoom' : 'Enable Zoom (hover image)'}
        </button>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div>
          <p className="text-xs font-medium text-gray-500 mb-1 text-center">Original</p>
          <div className={zoom ? 'zoom-container rounded-lg border border-gray-200' : 'rounded-lg border border-gray-200 overflow-hidden'}>
            <img
              src={resolveImageUrl(originalUrl)}
              alt="Original X-ray"
              className={zoom ? 'zoom-image' : 'w-full block'}
            />
          </div>
        </div>
        <div>
          <p className="text-xs font-medium text-gray-500 mb-1 text-center">Enhanced</p>
          <div className={zoom ? 'zoom-container rounded-lg border border-gray-200' : 'rounded-lg border border-gray-200 overflow-hidden'}>
            <img
              src={resolveImageUrl(enhancedUrl)}
              alt="Enhanced X-ray"
              className={zoom ? 'zoom-image' : 'w-full block'}
            />
          </div>
        </div>
      </div>
    </div>
  )
}
