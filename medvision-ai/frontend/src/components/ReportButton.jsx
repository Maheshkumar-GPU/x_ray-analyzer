import React from 'react'
import { getReportUrl } from '../api/api'

export default function ReportButton({ imageId }) {
  return (
    <a
      href={getReportUrl(imageId)}
      target="_blank"
      rel="noopener noreferrer"
      className="inline-flex items-center justify-center gap-2 bg-medblue-900 hover:bg-medblue-700 text-white text-sm font-medium px-4 py-2 rounded-lg transition-colors"
    >
      Download PDF Report
    </a>
  )
}
