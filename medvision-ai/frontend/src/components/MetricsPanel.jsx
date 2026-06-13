import React from 'react'

function MetricCard({ label, value, unit, hint }) {
  return (
    <div className="bg-medblue-50 rounded-lg p-3 text-center">
      <p className="text-xs text-gray-500">{label}</p>
      <p className="text-xl font-bold text-medblue-900">
        {value}
        {unit && <span className="text-sm font-normal text-gray-500"> {unit}</span>}
      </p>
      {hint && <p className="text-[10px] text-gray-400 mt-0.5">{hint}</p>}
    </div>
  )
}

export default function MetricsPanel({ metrics }) {
  if (!metrics) return null

  return (
    <div>
      <h3 className="font-semibold text-medblue-900 mb-2">Quality Metrics</h3>
      <div className="grid grid-cols-3 gap-3">
        <MetricCard
          label="SSIM"
          value={metrics.ssim.toFixed(3)}
          hint="Structural similarity (0-1)"
        />
        <MetricCard
          label="PSNR"
          value={metrics.psnr.toFixed(2)}
          unit="dB"
          hint="Peak signal-to-noise ratio"
        />
        <MetricCard
          label="Processing Time"
          value={metrics.processing_time_ms.toFixed(1)}
          unit="ms"
          hint="Enhancement pipeline duration"
        />
      </div>
    </div>
  )
}
